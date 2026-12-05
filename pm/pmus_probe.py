"""Polymarket US public gateway: list markets and probe for book/price-history endpoints."""
import json, sys
sys.path.insert(0, "pm")
from probe import get
G = "https://gateway.polymarket.us"
for path, p in [("/v1/markets", {"limit": 3}), ("/v1/markets", {"limit": 3, "offset": 100, "active": "true"}),
                ("/v1/events", {"limit": 2}), ("/v1/categories", None), ("/v1/series", {"limit": 2}),
                ("/v1/markets/1", None), ("/v1/markets/1/book", None), ("/v1/markets/aec-nfl-lac-ten-2025-11-02", None),
                ("/v1/markets/aec-nfl-lac-ten-2025-11-02/book", None), ("/v1/book", {"market": "aec-nfl-lac-ten-2025-11-02"}),
                ("/v1/orderbook/aec-nfl-lac-ten-2025-11-02", None), ("/v1/markets/aec-nfl-lac-ten-2025-11-02/prices-history", None),
                ("/v1/prices-history", {"market": "aec-nfl-lac-ten-2025-11-02"}), ("/v1/trades", {"limit": 2})]:
    s, j = get(G + path, p)
    print(f"\n### [{s}] {path} {p}\n{json.dumps(j)[:1200] if not isinstance(j, str) else j[:400]}")
