
# Assignment 2. Project Plan, Requirements and Design


## PantryPlan · Software requirements specification


SE-2422-07 · Graduation project · Trimester 2 · PA2 v0.2


Yerassyl Alimbek (YA), Yerkebulan Abdissattar (AB) and Yerassyl Ginayat (YG)


Assignment 1, version 1.1 [1], defines the project scope and success criteria. This specification fixes the behaviours needed to implement them. A cook can plan the same meal twice. Each occurrence must affect the grocery total, even when the two entries refer to one recipe.


## 1   Requirements and acceptance conditions

|ID|The system shall|Acceptance condition|
|---|---|---|
|F1|Suggest canonical pantry labels by prefix and allow addition and removal.|30 entries edited in under 120 s without reload. Duplicate labels occupy one position.|
|F2|Return up to ten different eligible recipes in descending score order.|Return all if fewer than ten qualify. Break ties by ascending ID. Never return an excluded item.|
|F3|Show matched pantry labels and applied exclusions on every card.|The explanation agrees with the input and ingredient metadata on all 20 sampled cards.|
|F4|Store one recipe per day and slot for seven days with two slots per day.|Reload restores all slots. Removing one occurrence preserves the other.|
|F5|Recompute quantities from every occupied slot after each change.|Five recipes produce one row per ingredient and compatible unit with exact totals.|
|F6|Support manual list entries, check marks and plain text export.|Export includes manual items, quantities and checked state in displayed order.|

## Business rules


BR1. A recipe qualifies if at least one canonical ingredient matches the pantry and none matches an exclusion. An exclusion wins a conflict. Empty input yields no cards. Ingredient filtering cannot guarantee allergy safety.


BR2. Count each slot once. Group by ingredient ID and normalized unit. Keep grams and pieces separate. Flag missing quantities for manual checking. Pantry presence alone never implies a sufficient quantity.


BR3. Changing a slot replaces its previous recipe atomically. A change of exclusions invalidates conflicting slots and requires confirmation before saving.


# 2   Quality requirements and acceptance tests

|ID|Quality requirement|Verification threshold|
|---|---|---|
|N1|Validate labels, IDs and input size before processing.|Reject unknown IDs and bodies over 4,096 bytes. No state change on failure.|
|N2|Isolate each plan by session. Keep pantry contents and identity out of logs.|Zero cross-session reads or writes. No raw inputs in application logs.|
|N3|Reproduce the offline comparison using one frozen dataset and configuration.|Same ranked IDs on repeat. Precision difference ≥ −0.01 and coverage ≥ 20% for hybrid adoption.|
|N4|Allow independent completion of the core workflow.|At least four of five finish unaided. Median ease ≥ 4 on a five-point scale.|
|N5|Trace release work to an owner, week, status and reproducible version.|All eight issues accessible to assessor. Fresh checkout passes documented tests.|

## Planned tests and design traceability


Each test below is an acceptance plan. Section 8 distinguishes the narrower automated checks already executed. Component names match the target architecture.

|Test|Requirement and task|Component|Input or action|Expected result|
|---|---|---|---|---|
|T1|F1 · B01|UI|Enter 30 labels, repeat one and remove it.|29 remain in under 120 s without reload.|
|T2|F2 · B02|Filter, ranker|20 pantries, popular banned items, score ties and empty input.|Zero violations. Unique top ten, ID tie order and empty result for empty pantry.|
|T3|F3 · B02|Ranker, UI|Inspect first card in each T2 nonempty case.|20 exact intersections and exclusion sets.|
|T4|F4 · B03|Plan|Fill 14 slots, reload, delete one and try day 8.|13 retained. Invalid day rejected.|
|T5|F5 · B03|List|Five recipes use 10, 20, 30, 40 g and 1 piece of tomato.|100 g and 1 piece on separate lines.|
|T6|F6 · B05|List, UI|Add soap, tick soap and export.|Checked soap appears once in text.|
|T7|N1 · B01, B07|API|Send ID 9999 and 4,097 bytes separately.|400 and 413. Plan unchanged.|
|T8|N2 · B04, B07|API, store|Session B requests A’s plan. Inspect logs.|404, no write and no pantry values logged.|
|T9|N3 · B06|Evaluator|Replay frozen split twice.|Identical IDs. Apply N3 adoption rule.|
|T10|N4 · B07|UI|Five cooks plan and export unaided.|N4 thresholds met or failures recorded.|
|T11|N5 · B05, B08|Release|Open board and clone tag as reviewer.|Eight linked issues, tests green, review recorded.|

# 3   Product backlog and delivery order


The PantryPlan Delivery board uses PP identifiers. B01–B08 are stable aliases in the report and issue titles. Estimates include implementation and checks. Major tasks protect the midterm path or the validity of the evaluation. Normal tasks remain required for release.

|Task and issue|Owner, effort|Due and priority|Depends on|Implementation and acceptance|
|---|---|---|---|---|
|B01 PP-35|AB 5 h|W5 Major|SRS|F1, N1. Add suggestions and request validation. Pass T1 and the label and size checks of T7.|
|B02 PP-36|YA 6 h|W5 Major|R1 trial|F2, F3. Map aliases to canonical labels. Replay T2 and T3 against a small curated fixture.|
|B03 PP-37|YG 7 h|W5 Major|B01, B02|F4, F5. Save slots and recompute unit totals. Pass T4 and T5.|
|B04 PP-38|AB 4 h|W5 Major|B01–03|N2, F4, F5. Join the browser flow to session storage. Run T8 and demonstrate removal after reload.|
|B05 PP-39|YG 12 h|W6 Normal|B04|F6, N5. Add list controls, export and CI. Pass T6 and the reviewed build check in T11.|
|B06 PP-40|YA 22 h|W8 Major|B02|N3, F2. Freeze input hashes, implement both rankers and report T9 including missed targets.|
|B07 PP-41|AB 14 h|W8 Normal|B04, B05|N4, N1, N2. Repeat T7–T8 on the release and document all T10 outcomes with consent.|
|B08 PP-42|YG 12 h|W10 Normal|B05–07|N5. Rebuild on a clean machine, verify links and rehearse the tagged demo. Close T11.|

## Business rule checks


BR1 maps to B02 and T2. Include a label present in both input sets and expect no recipe containing it. BR2 maps to B03 and T5. Repeat with a missing quantity and expect a manual check flag. For BR3, extend B03 and T4 by excluding a scheduled ingredient. Cancel must preserve the prior state. Confirm must remove the conflict and recalculate the list.


## Board and evidence


[PantryPlan Delivery board](https://pantryplan-team.youtrack.cloud/agiles/204-1/218-1)


[Project issue list · PP-35 through PP-42](https://pantryplan-team.youtrack.cloud/issues/PP)


[GitHub · pa2-design branch · executable work](https://github.com/Yerasylll/PantryPlan-food-recommendation/tree/pa2-design/pa2)


The code version is pa2-v0.2. The eight tasks begin in Submitted state. A passing synthetic test leaves B02 open until the real-label fixture passes. T11 includes a separate instructor access check because a team login cannot establish what an external reviewer sees.


# 4   Risk register and contingency


Probability P is a planning estimate for the remainder of the course. P1 = 10%, P2 = 25%, P3 = 50%, P4 = 75%. Impact I1 costs up to 2 h, I2 costs over 2 to 5 h, I3 costs over 5 to 8 h and I4 exceeds 8 h or blocks a valid release. Score = P level × I level. Scores 1–3 are low, 4–7 medium and 8–16 high.

|Risk and owner|Cause and consequence|P × I and loss|Trigger|Response and mitigation|
|---|---|---|---|---|
|R1 YA Technical|An alias bypasses a ban and invalidates recommendations.|3 × 4 = 12 High, 10 h|One forbidden result or unexplained match|Avoid. Normalize before filtering, reject unresolved labels and run adversarial cases on every change.|
|R2 YA Data|Future ratings enter popularity counts and inflate quality.|2 × 4 = 8 High, 9 h|Any training date at or after cutoff|Prevent. Assert date ranges, invalidate the run and rebuild from frozen files.|
|R3 YG Schedule|Late API changes delay the demo.|3 × 3 = 9 High, 6 h|Slot contract unstable by W5 day 3|Reduce. Freeze a fixture on day 1 and defer visual polish to W6.|
|R4 AB Resource|Participant cancellations leave an incomplete pilot.|2 × 3 = 6 Medium, 6 h|Fewer than five bookings by W7 end|Reduce. Invite two reserves with consent. Report actual sample if short.|
|R5 YG Financial|Free hosting fails before review and a paid month is considered.|2 × 2 = 4 Medium, 3 h|Two failed cold starts on rehearsal day|Avoid spending. Prepare a local build and use loopback for the defence.|
|R6 AB Security|A missing session predicate exposes another plan.|2 × 4 = 8 High, 9 h|Any T8 failure|Block release. Scope every query to the session and rerun isolation tests.|
|R7 YA Quality|Sparse history weakens the pantry proxy and ranking.|3 × 3 = 9 High, 8 h|Either N3 threshold missed|Accept the finding. Keep filtered popularity and publish both outcomes.|

## Exposure and uncertainty


R5 assumes a hypothetical one-month allowance of 5,000 KZT. Gross exposure is 0.25 × 5,000 = 1,250 KZT. At 3,000–7,000 KZT it ranges from 750 to 1,750 KZT. This is a scenario estimate, not a vendor quote. The local fallback keeps planned cash spending at zero. Student time has no agreed hourly rate, so R3 has expected effort of 0.50 × 6 = 3 h. Risks can overlap.


# 5   Evaluation protocol


## Data and leakage controls


Use the Food.com recipes and interactions archive [5]. Before the first run, record the download date, licence, file names, SHA-256 hashes, row counts and script revision. Keep raw files outside Git. Remove duplicate user, recipe and date tuples by retaining the highest rating. Treat ratings of four or five as positive.


Train on interactions from 1 January 2010 through 31 December 2016. Test from 1 January 2017 through 31 December 2018. Select the 1,500 recipes with the most training positives among recipes available by the cutoff, breaking ties by ID. Fit vocabulary, IDF and popularity only on the training catalogue. Abort if any split assertion fails.


For each user with at least three positive training recipes, use the ten most frequent ingredient labels from their last three positives, breaking ties alphabetically. This proxy measures historical preference and cannot establish actual kitchen stock. Use no inferred exclusions. Evaluate exclusions separately under SC1.


Remove already rated recipes and apply BR1 to both methods. Keep users with at least five eligible candidates and one eligible test positive. Report counts before and after selection, including users with no hits available. If none qualify, report infeasibility and revise the protocol before a new experiment.


## Comparison and decision


Rank all eligible recipes by training positive count for the baseline. For the hybrid, use 0.8 times binary TF-IDF cosine plus 0.2 times positive count divided by the largest training count, using one if the maximum is zero. Break ties by ID. This fixes the previously unspecified popularity weight in PA1. Do not tune it on test outcomes.

|PA1 criterion|Procedure and retained evidence|
|---|---|
|SC1, SC3|Run T2 and T3 on 20 fixed cases. Save card IDs and explanations, inspect 20 screenshots and require zero conflicts and 20 correct reasons.|
|SC2|Average hits divided by five across users. Also report binary NDCG@5 using log₂(rank + 1) discounts and the ideal eligible ordering. Coverage is the union of top-five IDs divided by the union of eligible IDs.|
|SC2 decision|Use 1,000 paired user bootstrap samples with seed 42 and percentile limits 2.5 and 97.5%. Save per-user scores, interval and coverage. Keep filtered popularity if either N3 target fails.|
|SC4, SC5|Keep T5 totals. After consent, observe five adults using their usual method and PantryPlan on equivalent tasks, alternating starting order. Record hints, completion and ease from 1 to 5. Retain anonymous totals.|
|SC6|Archive issue IDs, status, owner and target week with T11 results and reviewer access evidence.|

# 6   Architecture and data design


## View A. C4 containers and deployment


![Architecture 0](view0.png)


The cook uses a browser on the demonstration laptop. The FastAPI process binds to loopback and serves static files and same-origin JSON. Only the API writes SQLite. A separate read-only evaluator reads a frozen catalogue and writes aggregate reports. No live Kaggle call, profile or external scoring service is needed.


## View B. C4 components inside the API


![Architecture 1](view1.png)

|Interface|Request and result|Failure behaviour|
|---|---|---|
|POST /rank|Canonical pantry and exclusion arrays return IDs, matching labels and exclusions.|Unknown labels give 400. An empty match returns 200 with an empty array.|
|PUT /plan/{day}/{slot}|Body contains recipe ID or null. Replace or remove within the current session and return updated totals.|Reject invalid bounds with 400. Roll back on a storage error.|
|GET /plan and GET /list|Read the current slots or grouped quantities and manual entries.|Foreign identifiers give 404. Responses prohibit caching.|

## View C. UML data model


![Architecture 2](view2.png)


Slot has a unique key on session, day and position. Day ranges from 1 to 7 and position from 1 to 2. Recipe and ingredient IDs are foreign keys on each line. Store positive decimal quantities or null. Rebuild totals in the same transaction as the slot change. ManualEntry stores session ID, item, unit, amount and a checked flag. Derived checks use a session, item and unit key. POST /list/manual adds an entry. PATCH /list/check updates a flag. The browser serializes the returned list as UTF-8 text.


Issue a random opaque session cookie with HttpOnly and SameSite=Strict. Validate the request origin for writes and scope every query by session. Delete expired plans after 24 hours of inactivity. These views describe the target. Section 8 identifies the implemented subset.


# 7   Architecture decisions and standards


## ADR-01. Apply eligibility before scoring


F2, F3 and N3 require stable candidates and reasons. Scoring all recipes and removing banned entries from the top ten is simple, but a full top ten can disappear while valid recipes remain below it. A finite score penalty can also be outweighed by popularity. The decision criteria are zero conflicts, complete eligible lists and identical comparison pools.


Select a shared eligibility function before either scorer. Carry the matched set into the explanation. This costs a catalogue scan and makes vocabulary maintenance critical. A failed label lookup must stop the request. T2 and T3 protect the decision. The R1 experiment supports it for exact labels only.


## ADR-02. Store slots and derive the grocery list


F4–F6 and N2 require reversible edits, reload recovery and session isolation. Saving a second editable copy of all totals makes reads cheap but requires every deletion to update both representations. Browser-only storage would simplify deployment but cannot exercise server-side session isolation.


Select session-scoped slots and independent manual entries. Derive totals from at most 14 slots, retaining checks by normalized item and unit. Drop a check when its total changes. This adds read work but keeps a single source for quantities. T4–T6 and T8 cover deletion, manual edits and ownership. Reconsider caching if measured reads become slow.


## Standards applicability

|Guidance|Selected application|Evidence or check|
|---|---|---|
|ISO/IEC/IEEE 29148:2018 [2]|F2 specifies ordering and empty behaviour. N1 gives an explicit boundary. Each has a stable ID and test.|Inspect T2 and T7, then trace PP-36 to the filter and PP-35 to API validation.|
|ISO/IEC/IEEE 42010:2022 [3]|View A addresses the operator’s deployment boundary. B answers the developer’s ordering concern. C addresses plan integrity for the maintainer.|Check that B routes writes to the store shown in A and C enforces the slot constraint in ADR-02.|
|Kazakhstan Law No. 94-V [4], Arts. 7–8|Consent and processing conditions matter if pilot records identify people. Collect minimum information and keep consent records separate.|Before recruitment confirm applicability, retention and storage with the supervisor. Keep dated advice and an approved consent form privately.|

These are selected design checks. National applicability awaits supervisor confirmation. No certification or supervisor approval is claimed.


# 8   Proof of concept and implementation evidence


## R1 experiment


Can a highly popular banned recipe enter the top ten, or can the displayed match differ from the ingredients actually used? The protocol in commit 0d3460c predates the implementation in 3b9b3cd. The pass condition was ten distinct eligible recipes in every positive case, zero conflicts and 200 exact nonempty explanations. Both empty cases must return no results.


The fixture crosses 30 grains, ten sauces and five toppings to form 1,500 recipes. Case j from 0 to 19 uses grain j and sauce j modulo 10, banning topping j modulo 5. Every banned recipe receives a count of 1,000,000. Others receive their ID. The scorer computes cosine with smoothed inverse document frequencies and adds normalized popularity.

|Check|Observed result|Evidence under pa2/|
|---|---|---|
|Adversarial ranking|20 cases, 200 cards, no violations and 200 exact explanations.|test_core.py and results.txt|
|Boundary and quantity checks|Empty pantry and all toppings banned returned no cards. Invalid label and fifteenth slot rejected. Two recipes shared two units each of grain and sauce.|test_core.py|
|HTTP integration|Selecting recipe 4 twice returned grain0 × 2 and sauce0 × 2. ID 9999 returned 400. All five tests passed.|test_http.py and suite.txt, commit 854dc69|
|Later control|Disabling exclusions with the same inputs exposed the banned label on 120 of 200 cards.|control.py and control.txt, commit cf9008f|

## Decision and remaining risk


Keep the filter in front of scoring. The control shows that the fixture can expose a missing filter. For exact labels only, revise R1 from 3 × 4 to 1 × 4 = 4. Retain 12 for untested aliases. PP-36 therefore requires a curated vocabulary replay. No precision, coverage or usability result follows from synthetic cards.


## Reproduction and current limits


From a checkout of pa2-design, enter pa2 and run python3 -m unittest -v, then python3 control.py and python3 server.py with Python 3.12. Open http://127.0.0.1:8091/ and add the first card twice. The standard-library form posts the plan back to the same process. Reset clears the selection.


The new slice supports ranking, reasons, repeated additions and unit counts. It uses synthetic labels and carries IDs in the form. FastAPI routes, real units, slot editing, persistence and isolated sessions remain for Week 5. The older JavaScript application is outside this evidence.


# 9   Delivery plan and effort


The PA1 ceiling is 150 person-hours across the team. The planning allowance through Week 4 is 60 h, split into 25 h for discovery and reading, 20 h for requirements and design and 15 h for the trial, integration and evidence. These are budget assumptions. Actual time needs reconciliation against team records.


## Week 5 sprint. One working meal plan

|Day and owner|Work and dependencies|Exit evidence|
|---|---|---|
|1–2 AB, 5 h|B01. Agree request fields on day 1. Spend 3 h on suggestions and 2 h on validation.|T1 timer and T7 invalid-input responses.|
|1–2 YA, 6 h|B02. Spend 2 h curating ingredient aliases, 2 h connecting the rank route and 2 h replaying cases.|T2 and T3 with real labels. Include a conflict between pantry and exclusion.|
|3–4 YG, 7 h|B03 after both contracts. Spend 3 h on schema and slot writes, 2 h on totals and 2 h on tests.|T4 reload and deletion. T5 totals for grams and pieces.|
|5 AB, 4 h|B04 after B03. Spend 2 h wiring session checks and 2 h on replay and rehearsal.|T8 isolation report. Add a meal twice, reload, remove one and show the corrected list.|

## Remaining milestones

|Week|Hours and owner|Dependency and deliverable|
|---|---|---|
|5 Midterm|22 total|B01–04 as above. Demo from pantry to updated grocery list.|
|6 Assignment 3|12 YG, 6 YA|B05 after B04. Add controls and export, review CI and tag. B06 freezes the split after B02.|
|7 Verification|10 YA, 6 AB|B06 runs both scorers. B07 repeats security tests after B05 and prepares pilot with approval.|
|8 Assignment 4|6 YA, 8 AB|B06 reports intervals and efficiency. B07 runs sessions and reports failures. Archive evidence.|
|9 Deployment|7 YG|B08 after B05–07. Verify local deployment, clean clone and instructions.|
|10 Endterm|5 YG|B08 packages the release, checks access and leads the readiness review.|

The remaining 82 h comprise 28 h for YA, 23 h for AB and 31 h for YG. With 8 h held in reserve, 60 + 82 + 8 = 150 h. B06 is largest because data preparation, two runs and interpretation need separate checks. Existing laptops, local SQLite and free tooling require no new purchases.


# 10   Contingency, responsibilities and sources


## Critical contingency for R1


If one excluded alias survives T2, YA stops hybrid release and keeps the failing case. Restrict the demo to a verified ingredient list. Apply the same corrected eligibility check to popularity and hybrid scoring. If filtering still fails, disable recommendations and demonstrate only selection from a manually verified fixture. Record the missed scope.


Allow 4 h for alias mapping, 3 h for replay and 3 h for integration. Use 8 reserve hours and replace 2 h of Week 6 interface polish with regression checks. Keep export and CI. No paid service is needed. If the check still fails on day 5, disclose the restricted demo and repeat T2 before reopening the ranking route.


## Individual contribution statements

|Member|Assigned responsibility and evidence to explain|
|---|---|
|Yerassyl Alimbek|PP-36 and PP-40. Reproduce the ranking trial and control, explain ADR-01 and verify the temporal split.|
|Yerkebulan Abdissattar|PP-35, PP-38 and PP-41. Trace F1 and N2 to T1 and T8, rehearse the user flow and check pilot consent.|
|Yerassyl Ginayat|PP-37, PP-39 and PP-42. Trace F5 to T5, explain ADR-02 and verify the release estimate and deployment.|

These statements record assigned ownership. The automated run and issue assignments do not establish individual authorship or completed peer review.


## AI Use Statement


OpenAI Codex drafted the specification, design, diagrams, risk estimates and plans, generated the Python slice and tests, ran the checks and prepared the report and repository and board updates. Key prompts are recorded in docs/ai-log.md. Team review, supervisor decisions and participant sessions require separate evidence.


## References


[1] Team SE-2422-07. PantryPlan, PA1 v1.1, 15 December 2026, §§3.6–4.4 and Appendix B. Course brief, Assignment 2, §§2–6.


[[2] ISO/IEC/IEEE 29148:2018. Requirements engineering.](https://www.iso.org/standard/72089.html)


[[3] ISO/IEC/IEEE 42010:2022. Architecture description.](https://www.iso.org/standard/74393.html)


[[4] Republic of Kazakhstan. On Personal Data and their Protection, No. 94-V.](https://adilet.zan.kz/rus/docs/Z1300000094)


[[5] S. Li. Food.com Recipes and Interactions. Kaggle. Planned evaluation source.](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions)
