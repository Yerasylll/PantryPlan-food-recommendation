# PantryPlan PA2 · v0.2
New course work lives here. The older JavaScript prototype in the parent directory is separate. Use CPython 3.12 with the standard library on a local machine.

    git clone --branch pa2-design https://github.com/Yerasylll/PantryPlan-food-recommendation.git
    cd PantryPlan-food-recommendation/pa2
    python3 -m unittest -v
    python3 control.py
    python3 server.py

Open http://127.0.0.1:8091/ and click Add on recipe 4 twice with the defaults. Expect grain0, sauce0 and topping4 twice each. Rank and reset clears the plan. Try an unknown label for HTTP 400. Stop with Ctrl-C. Use only synthetic labels on loopback. No persistence, real food, authentication or allergy protection.

protocol.md was committed before testing. results.txt records the first four checks. suite.txt adds an HTTP test using an ephemeral port. control.txt is a later diagnostic with filtering disabled. Wall time and log stamps vary. See design.md for acceptance tests, ADRs, remaining work and the evaluation protocol. The board uses PP-35 through PP-42. No human review or user study is implied by test logs.
