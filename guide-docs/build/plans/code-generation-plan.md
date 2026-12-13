# Code Generation Plan — Module 4

## Steps

- [x] **Step 1:** Add imports at the top of `claim_rules.py`
  - Import `re` for regex-based whitespace normalization
  - `datetime` is already imported; confirm `date` is available

- [x] **Step 2:** Write the `_normalize_vendor()` helper function
  - Strip leading/trailing whitespace from the vendor string
  - Convert to lowercase
  - Use `re.sub(r"\s+", " ", ...)` to reduce all runs of whitespace to a single space
  - Return the normalized string
  - Add a docstring explaining its purpose for duplicate detection

- [x] **Step 3:** Parse the expense date and calculate age
  - Convert `claim["expense_date"]` from string to `datetime.date` using `date.fromisoformat()`
  - Calculate age in days: `age_days = (today - expense_date).days`

- [x] **Step 4:** Build the duplicate detection set
  - Create an empty set for `(normalized_vendor, date)` pairs
  - Loop through `earlier_claims`
  - For each earlier claim, normalize its vendor and add `(normalized_vendor, earlier_claim["expense_date"])` to the set
  - This builds the set once, making each duplicate check O(1)

- [x] **Step 5:** Check FIN-001 (meal limit)
  - Get the employee's grade from `claim["grade"]`
  - Look up the meal limit in `rules["meal_limit"].get(grade)`
  - If the grade has no limit, mark the check as failed
  - If the limit exists, compare `claim["amount"] <= limit`
  - Create the check dictionary with:
    - `rule_id`: "FIN-001"
    - `name`: "Meal limit for grade"
    - `checked`: Include the amount, limit, and grade in the description
    - `passed`: True if amount <= limit and limit was found, False otherwise

- [x] **Step 6:** Check FIN-003 (deadline)
  - Get `max_age_days` from `rules["max_age_days"]`
  - Compare `age_days <= max_age_days`
  - Create the check dictionary with:
    - `rule_id`: "FIN-003"
    - `name`: "Submission deadline"
    - `checked`: Include the expense date, today's date, and age in days
    - `passed`: True if age_days <= max_age_days, False otherwise

- [x] **Step 7:** Check FIN-008 (duplicate)
  - Normalize the new claim's vendor using `_normalize_vendor()`
  - Check if `(normalized_vendor, claim["expense_date"])` is in the duplicate set
  - Create the check dictionary with:
    - `rule_id`: "FIN-008"
    - `name`: "Duplicate claim"
    - `checked`: Include the vendor and date being checked
    - `passed`: True if NOT a duplicate, False if it is a duplicate

- [x] **Step 8:** Determine the decision and decided_by
  - If FIN-008 failed (duplicate): `decision = "refused"`, `decided_by = "FIN-008"`
  - Else if FIN-003 failed (too old): `decision = "refused"`, `decided_by = "FIN-003"`
  - Else if FIN-001 failed (over limit or no limit): `decision = "manager_review"`, `decided_by = ""`
  - Else (all three passed): `decision = "approved"`, `decided_by = "AUTO-001"`

- [x] **Step 9:** Return the result dictionary
  - Build and return `{"decision": decision, "decided_by": decided_by, "checks": [check1, check2, check3]}`
  - The checks list should be in order: FIN-001, FIN-003, FIN-008

- [x] **Step 10:** Run the module tests
  - Execute `uv run pytest tests/test_module4.py -v`
  - Verify all 11 tests pass
  - If any fail, debug and fix before proceeding

- [x] **Step 11:** Run all tests
  - Execute `uv run pytest`
  - Verify all tests pass, including earlier modules
  - Confirm no regressions

- [x] **Step 12:** Run the end-to-end test
  - Execute `uv run ask.py --receipt receipts/RC-14.png --as E012`
  - Execute `uv run ask.py "Yes, file it" --as E012`
  - Verify the output shows "Approved automatically (AUTO-001)"

- [x] **Step 13:** Run code quality checks
  - Execute `uv run check.py`
  - Verify all lines pass

