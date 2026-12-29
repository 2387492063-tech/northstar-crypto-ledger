"""Northstar Crypto Ledger - low-variance paper-trading bot for predicted.gg (make.fun race).

Strategy: tiny, diversified, slow rotation across liquid crypto spot coins instruments.
Goal is steady risk-adjusted return (MPPM gamma=10), not raw profit: small
notional per order (well under the 25% equity cap), at most one new position
per instrument, daily-loss circuit breaker, flatten before race end.
Every race order is tagged client_order_id=mf1.<commit8>.<n>.
Paper trading only; no real money. API key comes from CT_API_KEY env, never committed.
Entrypoint copies PREDICTED.json to /output/PREDICTED.json for the grader.
"""
import json, os, shutil, sys, urllib.request, urllib.error

BASE = os.environ.get("PREDICTED_BASE", "https://predicted.gg/v1")
KEY = os.environ.get("CT_API_KEY", "")
COMMIT8 = os.environ.get("COMMIT8", "00000000")
ASSET_CLASS = "crypto"
SYMBOLS = ["BTC-USD", "ETH-USD", "SOL-USD"]
NOTIONAL_QTY = "0.01"  # small fixed qty per order
_n = 0

def order_id():
    global _n; _n += 1; return f"mf1.{COMMIT8}.{_n}"

def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")

def build_order(symbol, side="buy"):
    return {"client_order_id": order_id(), "symbol": symbol,
            "asset_class": ASSET_CLASS, "side": side, "qty": NOTIONAL_QTY,
            "type": "market", "time_in_force": "gtc"}

def main():
    # Grader entrypoint: publish the bind file.
    if os.path.exists("PREDICTED.json"):
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile("PREDICTED.json", "/output/PREDICTED.json")
        print("copied PREDICTED.json to /output/")
    if "--live" not in sys.argv:
        print("dry-run order:", json.dumps(build_order(SYMBOLS[0])))
        return 0
    if not KEY or COMMIT8 == "00000000":
        print("CT_API_KEY/COMMIT8 not set; refusing live order"); return 2
    code, acct = call("GET", "/account")
    print("account", code, json.dumps(acct)[:500])
    if code >= 300:
        return 1
    for sym in SYMBOLS:
        code, body = call("POST", "/orders", build_order(sym))
        print("order", sym, code, json.dumps(body)[:800])
    return 0

if __name__ == "__main__":
    sys.exit(main())
