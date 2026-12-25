# PA2 v4 — PP-36, PP-38, PP-40, PP-41
Run from the root with Node 22+ and Python 3.12 using only standard libraries.

    npm test
    python3 -m unittest discover -s scripts -v
    (cd pa2 && python3 -m unittest -v)
    PORT=8094 python3 scripts/serve.py

Open http://127.0.0.1:8094/#pantry in a fresh local browser profile. Demo weeks may be prefilled. Use Milk 250 ml and no exclusions. Open Recipes, choose Banana oat bowl from the pantry panel and save Monday breakfast. Reload and open Meal planner. The general collection remains locally ranked. Existing weekly slots can be replaced. The old pa2/server.py is only a synthetic test fixture. Use evaluation.md for the independent Food.com comparison.

## Review notes
PR 5 provides scripts/hybrid.py. Counts and frequency weights use training data and the test window starts in 2017. The recorded bootstrap does not estimate uncertainty outside the 352 reachable users. The pantry service uses no rating counts for the 18 demo recipes. Its hard exclusions precede ordering. The original test assumed every ban leaves ten candidates. In the most restrictive case only four remain. The test now derives the expected length independently from catalogue metadata. The 4 KiB request limit is checked before parsing. Invalid allergen labels return 400. This local HTTP server exposes project files. Keep all private data outside the checkout and bind only to loopback.

Current scope differs from the target in pa2/design.md. Browser localStorage retains plans, a week has 21 slots and groceries deduct available quantities. Server sessions, a 14-slot limit and FastAPI/SQLite are proposed. PP-41 QA belongs to Alimbek. PP-40 remains open for independent replication. Code review by another team member remains pending.
