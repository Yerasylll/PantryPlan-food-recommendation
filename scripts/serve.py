"""Loopback-only prototype server, not a production backend.
GET /api/catalog and POST /api/recommend expose the Python reference engine.
Pantry matches use this API. Ordinary browsing stays local.
"""
import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from recommender import recommend
from hybrid import Ranker

ROOT = Path(__file__).resolve().parents[1]


class Handler(SimpleHTTPRequestHandler):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def reply(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/catalog":
            return self.reply(200, json.loads((ROOT / "catalog.json").read_text()))
        super().do_GET()

    def do_POST(self):
        if self.path != "/api/recommend":
            return self.reply(404, {"error": "Unknown endpoint"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size > 4096:
                return self.reply(413, {"error":"Request too large"})
            if size <= 0:
                return self.reply(400, {"error": "Request body must be 1–4096 bytes"})
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict) or not isinstance(
                data.get("profile", {}), dict
            ):
                raise ValueError("Expected an object with a profile object")
            if data.get("mode") == "pantry":
                catalog = json.loads((ROOT / "catalog.json").read_text())
                profile = data.get("profile", {})
                pantry = data.get("pantry", [])
                known = {p["id"] for p in catalog["products"]}
                for field in ("excluded", "avoidAllergens", "disliked", "liked", "preferred"):
                    values = profile.get(field, [])
                    if not isinstance(values, list) or not all(isinstance(x,str) for x in values):
                        raise ValueError("Invalid profile")
                if not isinstance(pantry,list) or not (set(pantry)|set(profile.get("excluded",[]))) <= known:
                    raise ValueError("Unknown pantry or exclusion")
                if not set(profile.get("avoidAllergens", [])) <= {a for r in catalog["recipes"] for a in r["allergens"]}:
                    raise ValueError("Unknown allergen")
                recipes = {r["id"]:r for r in recommend(catalog,profile)}
                items = {r["id"]:{x["productId"] for x in r["ingredients"]} for r in catalog["recipes"]}
                model = Ranker(items,{})
                pool = model.candidates(pantry) & recipes.keys()
                return self.reply(200, {"method":"pantry-neutral-prior","results":[
                    {"id":i,"matches":sorted(items[i].intersection(pantry))}
                    for i in model.order(pool,pantry)[:10]]})
            result = recommend(
                json.loads((ROOT / "catalog.json").read_text()),
                data.get("profile", {}),
                data.get("mode", "tfidf"),
                data.get("meal"),
            )
            self.reply(
                200,
                {
                    "method": "tfidf-reference"
                    if data.get("mode", "tfidf") == "tfidf"
                    else "time-baseline",
                    "results": result,
                },
            )
        except (ValueError, TypeError, KeyError, AttributeError) as exc:
            self.reply(400, {"error": str(exc)})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8091"))
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"PantryPlan: http://127.0.0.1:{port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
