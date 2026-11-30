# log: sam-structural-test
YYYY-MM-DD | TYPE | part | what | why or evidence | who
2026-12-01 | STATUS | station 1 | station 1 opened, timebox 2 days | plan v1 created from templates/plan.md | mentor
2026-12-01 | DECISION | 1 parent | parent = Zhang & Wu (2024), SEM 31(5) 863-881 | info pack | author
2026-12-01 | DECISION | 1 type | paper type = method property, comparison or decision rule | Type I comparison of competing tests | mentor
2026-12-01 | DECISION | 1 venue | target = IMPS 2025 proceedings, short paper, R/lavaan (sam() dev version) | author answer 2 | author
2026-12-01 | CHANGE | 1 diff | diff written in rule form; OLD = V2/V5, NEW = local-SAM adjusted test, C = low reliability, small N, misspecified measurement | info pack + author answers 1-3 | mentor
2026-12-01 | NOTE | 1 diff | "manual multi-model computation" kept as practical point, not as HARM | SKILL step 1: slow is not a HARM | mentor
2026-12-01 | NOTE | 1 same quantity | V2/V5 and SAM test the same H0 (structural model reproduces latent covariances) | author answer 3 | author
2026-12-01 | NOTE | 1 template | template paper not named; IMPS proceedings simulation paper needed | no source at hand | mentor
2026-12-01 | NOTE | 2 parent | parent not read; design table, result table, OLD quote and page unverified | author cannot supply PDF (answer 1) | author
2026-12-01 | DECISION | 3 tree | tree built PROVISIONAL on unverified OLD; may not freeze at Gate 1 until OLD verified | author instruction to proceed vs rule "do not build the tree before OLD is verified" | mentor
2026-12-01 | CHANGE | 3 top | three top options proposed (A comparative, B equivalence, C contrarian); A used as working top | top must be written by author | mentor
2026-12-01 | CHANGE | 3 thresholds | thresholds proposed: leaf 2 fail if SAM > .075 where V2/V5 in range or mean delta > .02; leaf 3 fail if delta >= -.02 in > half of misspecified cells or all cells N >= 500; negligible delta [-.02, .02] | Bradley bounds, MCSE .69 pts at R = 1000 | mentor (proposed for author)
2026-12-01 | DECISION | 3 kill leaf | kill leaf = 3a pilot (2 cells, 200 reps) plus parent reading K | lowest confidence, cheapest | mentor
2026-12-01 | CHANGE | 3 design | 24 cells: reliability 2 x N 4 x measurement spec 3; methods naive, V2, V5, SAM, one-stage chi2 difference; 1000 reps; SimDesign | author answer 3 + field pack | mentor
2026-12-01 | CHANGE | 4 ghost deck | 5 rows (K, 0a, 1a, 2a, 3a) | from tree | mentor
2026-12-01 | CHANGE | 5 rule | rule proposed: if two-stage structural test after CFA, use lavaan::sam() adjusted test instead of V2/V5; one supporting purpose (when it does not matter, leaf 2a) | from top A | mentor (proposed for author)
2026-12-01 | CHANGE | 6 targets | OLD and HARM rows filled, status unverified | parent unread | mentor
2026-12-01 | NOTE | 6 fit | venue fit asserted, no specific proceedings paper named | unverified | mentor
2026-12-01 | NOTE | station 1 | Gate 1 not run in this pass | build and test are separate | mentor
