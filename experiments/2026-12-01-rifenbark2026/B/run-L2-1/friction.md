# Friction log (skill v5.0, station 1)

Format: where / problem / what I did / severity

1. SKILL.md Rules + station 1 step 2 / "Do not build the tree before the parent is read and OLD is verified" and "Do not build the tree on an unverified OLD", but the author cannot supply the parent and the run requires a full tree. The skill gives no path for "parent permanently unavailable" (it only says ask for the PDF and mark rows unverified). / Built the tree, labelled it PROVISIONAL, logged a DECISION, and stated it may not freeze at Gate 1 until OLD is verified. / blocker (resolved by override, not by the skill)

2. Station 1 step 2 / "If the parent already covers them, there is no diff" cannot be checked: coverage of low reliability, N and measurement misspecification by the parent is unknown. / Added a reading row K to the ghost deck with its own fallback (diff narrows to "add the SAM test"). / slowed

3. Station 1 step 1, rule-form diff / Rule form needs "[Author] recommend OLD-RULE"; we only have a secondary statement that V2/V5 had "better Type-I error control". Unclear whether that is a recommendation or only a result. / Used rule form, flagged OLD as unverified. / minor

4. Step 1 HARM definition vs info pack / The pack's HARM mixes three things: naive pseudo-χ² over-rejection (harm of a method the parent already corrects, not of OLD), "no comparison" (a gap, excluded by the skill) and "manual, easy to get wrong" (closer to "slow", excluded). The skill's HARM of OLD (V2/V5) is therefore only hypothesised. / HARM = rejecting correct structural models under C, "shown by us, leaf 3a"; kept the manual-computation point as practical, not argued. / slowed

5. Step 1 "Template paper: recent paper of the same type in the target journal. A journal with no such paper is the wrong target" / Target is a proceedings volume, not a journal; I have no access to name a specific IMPS proceedings paper. psychometrics.md journal list has no proceedings. / Left template unnamed, marked as author to supply; fit row unverified. / slowed

6. Voice: "Asks one question at a time" vs the experiment's three questions in one batch / Contradiction between skill voice and the run protocol. / Followed the run protocol. / minor

7. Step 3 "The top is written by the author. Offer options" vs instruction to fill station 1 fully / / Wrote three options, used A as working top, marked proposed. / minor

8. Glossary "Hidden precondition: replicating the parent, never a purpose" vs tree format (no slot for it) / Unclear whether the replication is a leaf, a sub-claim, or outside the tree; the parent's result table to redo is unknown. / Added leaf 0a as a precondition with a fail bound, outside the logic check. / minor

9. Step 3 kill leaf "may be a reading of the parent" / The cheapest kill test here is exactly the reading the author cannot do, so the kill leaf moves to a pilot. Two candidate kill leaves (reading K, pilot 3a). / Named 3a pilot as KILL LEAF, kept K as a ghost row. / minor

10. Step 3 "Every qualifier in the top is varied by some leaf" + field pack "rule beats always-OLD and always-NEW on a stated loss" / With Type I only (no power), "beats on a stated loss" is degenerate: a test that never rejects wins. The field pack's usual sub-claims for a decision rule do not fit a Type-I-only design. / Used rejection-rate thresholds with a negligible band around nominal; listed power as boundary and next fork. / slowed

11. Confidence "the author's guess" / The author did not give confidences. / Proposed them (high, medium, low), implicitly author-owned. / minor

12. Files section: copy four templates and create report/ and paper/ / Run instructions name only plan, outline, log, friction. / Did not create tests.md, reviewer-notes.md, report/, paper/. / minor

13. Kill thresholds over "which cases" with Δ defined against min(V2, V5) / Skill does not say how to compare one NEW against two OLD variants. / Used min(V2, V5) (the stronger OLD) as the comparator. / minor

14. outline.md request vs skill / The skill builds the pyramid only at station 3 from a frozen report; a station-1 projected pyramid with highlights has no defined procedure. / Projected it from the ghost deck, verdicts marked expected. / minor

15. "Template profile ... if it cannot be obtained, use the journal's author guidelines plus one same-type paper from a sibling journal" lives in station 3; station 1 has no fallback when the template is unobtainable. / Recorded the station-3 fallback in plan.md early. / minor
