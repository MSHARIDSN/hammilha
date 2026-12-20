"""Storage for orders, subscriptions and the free daily quota.

Uses Supabase (REST, service-role key) when SUPABASE_URL and SUPABASE_SERVICE_KEY
are set; otherwise a local SQLite file (fine for testing, but Render's free disk is
wiped on every deploy, so production must use Supabase).
"""
import json
import os
import sqlite3
import threading
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone


def now_utc():
    return datetime.now(timezone.utc)


def iso(dt):
    return dt.astimezone(timezone.utc).isoformat()


def parse_iso(s):
    if isinstance(s, datetime):
        return s if s.tzinfo else s.replace(tzinfo=timezone.utc)
    s = s.replace("Z", "+00:00")
    dt = datetime.fromisoformat(s)
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


class SQLiteStore:
    kind = "sqlite"

    def __init__(self, path):
        self.lock = threading.Lock()
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
        create table if not exists hammilha_orders (
          id text primary key, email text, name text, plan text, amount real,
          charge_id text unique, status text, created_at text);
        create table if not exists hammilha_subs (
          code text primary key, email text, plan text, expires_at text,
          charge_id text unique, created_at text);
        create table if not exists hammilha_usage (
          key text, day text, count integer, primary key (key, day));
        """)

    def create_order(self, order):
        with self.lock:
            self.db.execute(
                "insert into hammilha_orders values (?,?,?,?,?,?,?,?)",
                (order["id"], order["email"], order["name"], order["plan"], order["amount"],
                 order.get("charge_id"), order["status"], iso(now_utc())))
            self.db.commit()

    def set_order_charge(self, order_id, charge_id):
        with self.lock:
            self.db.execute("update hammilha_orders set charge_id=? where id=?", (charge_id, order_id))
            self.db.commit()

    def get_order(self, order_id):
        r = self.db.execute("select * from hammilha_orders where id=?", (order_id,)).fetchone()
        return dict(r) if r else None

    def mark_order(self, order_id, status):
        with self.lock:
            self.db.execute("update hammilha_orders set status=? where id=?", (status, order_id))
            self.db.commit()

    def get_sub(self, code):
        r = self.db.execute("select * from hammilha_subs where code=?", (code,)).fetchone()
        return dict(r) if r else None

    def get_sub_by_charge(self, charge_id):
        r = self.db.execute("select * from hammilha_subs where charge_id=?", (charge_id,)).fetchone()
        return dict(r) if r else None

    def latest_expiry_for_email(self, email):
        r = self.db.execute("select max(expires_at) m from hammilha_subs where email=?", (email,)).fetchone()
        return parse_iso(r["m"]) if r and r["m"] else None

    def insert_sub(self, sub):
        """Insert; returns False if a sub for this charge already exists."""
        with self.lock:
            try:
                self.db.execute(
                    "insert into hammilha_subs values (?,?,?,?,?,?)",
                    (sub["code"], sub["email"], sub["plan"], iso(sub["expires_at"]),
                     sub["charge_id"], iso(now_utc())))
                self.db.commit()
                return True
            except sqlite3.IntegrityError:
                return False

    def consume(self, key, day, limit):
        """Atomically use one free download. Returns the new count, or -1 if over the limit."""
        with self.lock:
            r = self.db.execute("select count from hammilha_usage where key=? and day=?", (key, day)).fetchone()
            n = r["count"] if r else 0
            if n >= limit:
                return -1
            self.db.execute(
                "insert into hammilha_usage values (?,?,1) on conflict(key,day) do update set count=count+1",
                (key, day))
            self.db.commit()
            return n + 1

    def used(self, key, day):
        r = self.db.execute("select count from hammilha_usage where key=? and day=?", (key, day)).fetchone()
        return r["count"] if r else 0


class SupabaseStore:
    kind = "supabase"

    def __init__(self, url, key):
        self.base = url.rstrip("/") + "/rest/v1"
        self.key = key

    def _req(self, method, path, body=None, prefer=None):
        headers = {"apikey": self.key, "Content-Type": "application/json"}
        if self.key.startswith("eyJ"):  # legacy service_role JWT; new sb_secret_ keys go in apikey only
            headers["Authorization"] = "Bearer " + self.key
        if prefer:
            headers["Prefer"] = prefer
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base + path, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                raw = r.read()
                return r.status, (json.loads(raw) if raw else None)
        except urllib.error.HTTPError as e:
            raw = e.read()
            try:
                return e.code, json.loads(raw)
            except Exception:
                return e.code, raw.decode(errors="replace")

    def _one(self, table, col, val):
        q = urllib.parse.urlencode({col: "eq." + str(val), "limit": 1})
        status, rows = self._req("GET", f"/{table}?{q}")
        if status != 200:
            raise RuntimeError(f"supabase {table} read failed: {status} {rows}")
        return rows[0] if rows else None

    def create_order(self, order):
        status, res = self._req("POST", "/hammilha_orders", {
            "id": order["id"], "email": order["email"], "name": order["name"], "plan": order["plan"],
            "amount": order["amount"], "status": order["status"]})
        if status not in (200, 201):
            raise RuntimeError(f"create_order failed: {status} {res}")

    def set_order_charge(self, order_id, charge_id):
        self._req("PATCH", "/hammilha_orders?id=eq." + urllib.parse.quote(order_id), {"charge_id": charge_id})

    def get_order(self, order_id):
        return self._one("hammilha_orders", "id", order_id)

    def mark_order(self, order_id, status):
        self._req("PATCH", "/hammilha_orders?id=eq." + urllib.parse.quote(order_id), {"status": status})

    def get_sub(self, code):
        return self._one("hammilha_subs", "code", code)

    def get_sub_by_charge(self, charge_id):
        return self._one("hammilha_subs", "charge_id", charge_id)

    def latest_expiry_for_email(self, email):
        q = urllib.parse.urlencode({"email": "eq." + email, "order": "expires_at.desc", "limit": 1,
                                    "select": "expires_at"})
        status, rows = self._req("GET", "/hammilha_subs?" + q)
        return parse_iso(rows[0]["expires_at"]) if status == 200 and rows else None

    def insert_sub(self, sub):
        status, res = self._req("POST", "/hammilha_subs", {
            "code": sub["code"], "email": sub["email"], "plan": sub["plan"],
            "expires_at": iso(sub["expires_at"]), "charge_id": sub["charge_id"]})
        if status in (200, 201):
            return True
        if status == 409:
            return False
        raise RuntimeError(f"insert_sub failed: {status} {res}")

    def consume(self, key, day, limit):
        status, res = self._req("POST", "/rpc/hammilha_consume",
                                {"p_key": key, "p_day": day, "p_limit": limit})
        if status != 200:
            raise RuntimeError(f"consume failed: {status} {res}")
        return int(res)

    def used(self, key, day):
        q = urllib.parse.urlencode({"key": "eq." + key, "day": "eq." + day, "select": "count"})
        status, rows = self._req("GET", "/hammilha_usage?" + q)
        return rows[0]["count"] if status == 200 and rows else 0


def make_store():
    url, key = os.environ.get("SUPABASE_URL"), os.environ.get("SUPABASE_SERVICE_KEY")
    if url and key:
        return SupabaseStore(url, key)
    return SQLiteStore(os.environ.get("SQLITE_PATH", "hammilha.db"))
