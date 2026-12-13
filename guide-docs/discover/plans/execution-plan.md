# Execution Plan — Module 4

## Files to Change

### `claim_rules.py`
**What:** Replace the `raise NotImplementedError` line with the implementation of `decide_claim()`.

**Why:** This is the single deliverable for Module 4. The function enforces the three finance rules in plain Python.

**Changes:**
1. Import `datetime` and `re` at the top (for date parsing and vendor normalization)
2. Add a helper function `_normalize_vendor(vendor: str) -> str` that converts to lowercase and reduces whitespace runs to single spaces
3. Implement the main `decide_claim()` function with:
   - Parse `expense_date` string to `datetime.date`
   - Build a set of `(normalized_vendor, date)` pairs from `earlier_claims`
   - Check FIN-001: meal limit for the grade
   - Check FIN-003: deadline (age <= max_age_days)
   - Check FIN-008: duplicate lookup in the set
   - Determine decision and decided_by based on which checks passed
   - Return the result dictionary with decision, decided_by, and checks list

## Tests to Run

### 1. Module 4 unit tests
**Command:** `uv run pytest tests/test_module4.py -v`

**Expected:** All 11 tests pass.

### 2. All tests (earlier modules)
**Command:** `uv run pytest`

**Expected:** Every test passes, confirming we didn't break anything.

### 3. End-to-end claim filing
**Commands:**
```
uv run ask.py --receipt receipts/RC-14.png --as E012
uv run ask.py "Yes, file it" --as E012
```

**Expected:** The second command output shows "Approved automatically (AUTO-001)" and includes the claim ID.

### 4. Code quality checks
**Command:** `uv run check.py`

**Expected:** All lines pass (formatting, linting, type hints).

## What We Will Not Do

- **Not changing any other files.** The locked test file `tests/test_module4.py`, the integration code in `claim_decision.py`, and all other given files remain unchanged.

- **Not adding new features.** For example, we won't add logging, exception handling for malformed dates, or validation of the rules dictionary structure. The function assumes valid inputs as specified in its docstring.

- **Not optimizing prematurely.** The duplicate set approach is already efficient (O(1) lookup per check). We won't add caching, memoization, or other optimizations unless tests show a performance problem.

- **Not creating extra test files.** The 11 locked tests are comprehensive. If we wanted additional tests (e.g., edge cases like negative amounts or future dates), we'd add them in a new file, but that's not required for this module.

