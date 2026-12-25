# PP-40 replication plan
Follow pa2/design.md section 5 before examining scores. Use RAW_recipes.csv and RAW_interactions.csv from https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions outside the web root. Use recipe IDs ascending for equal-date history, ingredient text ascending for frequency ties, full recipe labels, no stemming, and distinct rated IDs for relevance. History may include training recipes outside the selected catalogue. Unseen pantry terms cannot match, omit from cosine. The interval is a paired percentile interval for hybrid minus popularity Precision@5. Report both methods even on failure. No reuse of prior experiment outputs.

## Reproduce on CPython 3.12
Extract the two RAW CSVs to ../data outside the repository. From the project root run

    python3 scripts/evaluate_food.py ../data ../data/private.jsonl
    python3 -m unittest discover -s scripts -p test_hybrid.py
    npm test

Downloaded 2026-12-25 (local clock). Dataset credit: Shuyang Li, Food.com Recipes and Interactions, Kaggle. No redistribution of records. Check licence before sharing any derived catalogue. food-results.txt records SHA-256 digests and row counts. Two clean runs produced byte-identical top-five lists and metrics. Local JSONL order follows sorted included user IDs without writing identifiers.

## Finding
352 of 12,199 users with enough training history had an eligible held-out positive. The remainder have no reachable positive under this protocol. Conditioning on that event limits inference to this subgroup. The pantry is inferred from preferences, not observed stock. Coverage rose from 2.21% to 33.62%. Precision@5 dropped from 1.648% to 1.420% (difference −0.227 percentage points, bootstrap interval −0.909 to +0.455). Both PA1 point thresholds pass, but superiority is unsupported. Retain hybrid for further validation. The existing site's 18 recipes lack aligned Food.com counts. Keep that UI separate from this offline comparison and label its neutral popularity prior explicitly.
