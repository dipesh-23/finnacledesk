# Requirements — Module 4: Claim Decision in Code

## Goal

Implement `decide_claim()` in `claim_rules.py` to enforce three finance rules in plain Python code that cannot be manipulated by prompt injection or AI confusion. The function receives all data as arguments (no AI calls, no file reads, no database queries, no system clock) so it's easy to test and audit.

## Functional Requirements

### FR-1: Meal limit by grade (FIN-001)
Check the claim amount against the meal limit for the employee's grade from the rules dictionary. A claim at or below the limit passes. A claim over the limit fails. If the grade has no known limit, the claim goes to manager review (not approved, not refused).

**Test:** `test_exactly_at_the_meal_limit_passes`, `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval`, `test_the_limit_depends_on_the_grade`, `test_no_known_limit_for_the_grade_goes_to_the_manager`

### FR-2: 30-day deadline (FIN-003)
Calculate the age of the expense as `(today - expense_date).days`. A claim at most `max_age_days` old passes (30 days passes). A claim older than that is refused with `decided_by` "FIN-003". Parse dates as `datetime.date` objects, never compare them as text.

**Test:** `test_thirty_days_old_passes`, `test_thirty_one_days_old_is_refused_by_fin_003`

### FR-3: Duplicate detection (FIN-008)
Build a set of `(normalized_vendor, expense_date)` pairs once from `earlier_claims`. Normalize vendors by converting to lowercase and reducing runs of whitespace to a single space. If the new claim's normalized vendor and date match any pair in the set, refuse it with `decided_by` "FIN-008". Duplicates take precedence: if a claim is both a duplicate and past the deadline, report it as a duplicate.

**Test:** `test_a_duplicate_is_refused_by_fin_008`, `test_same_vendor_on_another_day_is_not_a_duplicate`, `test_a_duplicate_wins_over_the_deadline`

### FR-4: Decision logic
Check all three rules in order and record each result. The decision follows this logic:
- If FIN-008 fails (duplicate): `{"decision": "refused", "decided_by": "FIN-008"}`
- Else if FIN-003 fails (too old): `{"decision": "refused", "decided_by": "FIN-003"}`
- Else if FIN-001 fails (over limit or no known limit): `{"decision": "manager_review", "decided_by": ""}`
- Else (all three pass): `{"decision": "approved", "decided_by": "AUTO-001"}`

**Test:** `test_a_claim_that_passes_all_three_rules_is_approved`

### FR-5: Audit trail
Return a list of three check dictionaries, one per rule, each with:
- `rule_id`: "FIN-001", "FIN-003", or "FIN-008"
- `name`: a short description of what the rule checks
- `checked`: specific values compared (e.g., "₹2501 against limit ₹2500 for grade 3")
- `passed`: `True` or `False`

**Test:** `test_each_check_says_what_was_compared`

## Guardrails

**G-1: No side effects.** `decide_claim()` is a pure function. It reads no files, calls no AI, queries no database, and checks no system clock. Everything it needs arrives as arguments. This makes the function deterministic: the same inputs always give the same decision. A model cannot change the outcome by manipulating its prompt or response.

**G-2: Conservative approval.** Anything not clearly fine goes to "manager_review", never to "approved". For example: a claim over the limit, a grade with no known limit, or any unexpected input. Only claims that pass all three rules unambiguously are approved. This prevents edge cases from slipping through to automatic approval.

**G-3: No code changes to given files.** The function signature, the locked test file `tests/test_module4.py`, and the integration code in `claim_decision.py` are not changed. This ensures the function fits into the existing system exactly as designed.

## How Each Requirement Will Be Tested

1. **Unit tests:** Run `uv run pytest tests/test_module4.py` (11 tests covering each rule, edge cases, precedence, and the check structure).

2. **Integration test:** Run `uv run pytest` to confirm all earlier modules still pass.

3. **End-to-end test:** File a real claim with `uv run ask.py --receipt receipts/RC-14.png --as E012`, confirm it with `uv run ask.py "Yes, file it" --as E012`, and verify it shows "Approved automatically (AUTO-001)".

4. **Code quality:** Run `uv run check.py` to verify formatting, linting, and type hints.

