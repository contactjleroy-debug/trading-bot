import os, ccxt, pandas as pd

ex = ccxt.binance({
    "apiKey": os.environ["KEY"],
    "secret": os.environ["SECRET"],
    "enableRateLimit": True,
})
ex.set_sandbox_mode(True)

SYM = "BTC/USDT"
AMT = 0.001
FORCE = os.environ.get("FORCE") == "true"

o = ex.fetch_ohlcv(SYM, "5m", limit=100)
df = pd.DataFrame(o, columns=["t", "o", "h", "l", "c", "v"])
df["f"] = df.c.ewm(span=20, adjust=False).mean()
df["s"] = df.c.ewm(span=50, adjust=False).mean()

a, b = df.iloc[-3], df.iloc[-2]
up = a.f <= a.s and b.f > b.s
down = a.f >= a.s and b.f < b.s

if FORCE or up:
    print(ex.create_market_buy_order(SYM, AMT))
elif down:
    print(ex.create_market_sell_order(SYM, AMT))
else:
    print("pas de signal")
