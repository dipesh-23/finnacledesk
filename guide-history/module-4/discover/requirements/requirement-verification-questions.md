# Requirements Verification Questions — Module 4

## Question 1: Vendor normalization for duplicate detection
When comparing vendors to find duplicates, how should we handle differences in spacing and capitalization?

**Options:**
- A. Lowercase and reduce all runs of whitespace to a single space (e.g., "Cafe  AROMA" becomes "cafe aroma") — **Recommended**
- B. Exact match only (case-sensitive, all spaces count)
- C. Case-insensitive but preserve spacing
- D. Other (please describe)

**Why recommended:** The docstring specifies "ignoring capitals and extra spaces", and the test file shows "CAFE AROMA" should match "Cafe  Aroma ". Option A implements this requirement and matches how `claims_store.py` already has a `normalise_vendor()` function defined (lowercase, spaces trimmed and reduced to single spaces).

*[Answer]:*
*[a. convert into uppercase not lowercase ]* 
---

## Question 2: Order of rule checking
Should we stop checking rules after the first failure, or check all three rules even if one fails?

**Options:**
- A. Check all three rules every time and report all results — **Recommended**
- B. Stop after the first failed rule
- C. Only check rules needed to make the decision
- D. Other (please describe)

**Why recommended:** The docstring says "three rules, in this order" and the test `test_each_check_says_what_was_compared` expects all checks to be present. Checking all rules gives a complete audit trail for the employee and manager.

*[Answer]:A*

---

## Question 3: Date parsing from string input
The claim's `expense_date` arrives as a string "YYYY-MM-DD". How should we parse it?

**Options:**
- A. Use `datetime.date.fromisoformat(expense_date)` — **Recommended**
- B. Use `datetime.datetime.strptime(expense_date, "%Y-%m-%d").date()`
- C. Split the string and construct date(year, month, day)
- D. Other (please describe)

**Why recommended:** `fromisoformat()` is the standard way to parse ISO 8601 date strings in Python 3.7+, it's concise and handles the exact format we receive.

*[Answer]:A*

---

## Question 4: When a claim is at the exact limit
If a claim amount equals the meal limit exactly (e.g., ₹2500 for grade 3), should it pass or fail?

**Options:**
- A. Pass (amount <= limit) — **Recommended**
- B. Fail (amount must be strictly less than limit)
- C. Send to manager review
- D. Other (please describe)

**Why recommended:** The test `test_exactly_at_the_meal_limit_passes` explicitly confirms that a claim at the exact limit should be approved. The finance policy says "up to your grade's limit" which includes the limit itself.

*[Answer]:A*

---

## Question 5: Grade with no meal limit
If the employee's grade is not in the meal_limit dictionary (empty string, unknown grade, or any other case), what should happen?

**Options:**
- A. Send to "manager_review" — **Recommended**
- B. Refuse the claim
- C. Use a default limit
- D. Other (please describe)

**Why recommended:** The docstring says "anything not clearly fine goes to 'manager_review', never to 'approved': for example a claim over the limit, or a grade with no limit on the rule card." The test `test_no_known_limit_for_the_grade_goes_to_the_manager` confirms this.

*[Answer]:A*

---

## Question 6: Describing what was checked
Each check needs a "checked" field describing what was compared. How detailed should this be?

**Options:**
- A. Include specific values (e.g., "₹2501 against limit ₹2500 for grade 3") — **Recommended**
- B. Generic description (e.g., "Amount checked against meal limit")
- C. Rule text only
- D. Other (please describe)

**Why recommended:** The test `test_each_check_says_what_was_compared` requires that `check["checked"]` exists and is a non-empty string. Looking at `claim_decision.py`, its checks include specific values like amounts and dates, which makes the audit trail useful. Specific values help the employee and manager understand exactly what was checked.

*[Answer]:A*

---

## Assumptions

1. **Date comparison:** We'll calculate age as `(today - expense_date).days` and compare against `max_age_days`. A claim 30 days old passes, 31 days fails.

2. **Duplicate precedence:** If a claim is both a duplicate AND past the deadline, we report it as a duplicate (FIN-008) because the docstring says "in this order" and the test `test_a_duplicate_wins_over_the_deadline` confirms duplicates are checked last.

3. **Return structure:** We'll return exactly three keys: "decision" (approved/refused/manager_review), "decided_by" (the rule_id or empty string), and "checks" (a list of check dictionaries).

4. **Check structure:** Each check will have exactly four keys: "rule_id", "name", "checked", "passed".

5. **Vendor comparison:** We'll normalize both the new claim's vendor and all earlier claims' vendors for the duplicate set, using lowercase and single spaces.

6. **Earlier claims filtering:** We build the duplicate set from ALL earlier_claims provided, regardless of their status (approved, refused, or manager_review), because the finance policy says "a bill that was already claimed" with no qualifier about its outcome.

