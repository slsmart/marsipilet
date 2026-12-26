"""Write the latest SPCX price to price.json. On any problem, exit without touching the old file."""
import datetime, json, math, pathlib, urllib.request
from zoneinfo import ZoneInfo

URL = "https://query1.finance.yahoo.com/v8/finance/chart/SPCX?range=5d&interval=1d"
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    m = json.load(r)["chart"]["result"][0]["meta"]
price = float(m["regularMarketPrice"])
if m["symbol"] != "SPCX" or m["currency"] != "USD" or not math.isfinite(price) or price <= 0:
    raise SystemExit(f"Unexpected quote: {m}")
day = datetime.datetime.fromtimestamp(m["regularMarketTime"], ZoneInfo("America/New_York")).date()
out = {"symbol": "SPCX", "currency": "USD", "price": round(price, 2), "date": day.isoformat()}
pathlib.Path(__file__).parent.parent.joinpath("price.json").write_text(json.dumps(out, indent=2) + "\n")
print(out)
