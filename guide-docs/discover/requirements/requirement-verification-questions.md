# Requirements Verification Questions: Module 3a

## Question 1: Date format in the CSV
The expense_claims.csv has dates in YYYY-MM-DD format already. Should the tool return them exactly as stored, or transform them?

**Options:**
A. Return dates exactly as they appear in the CSV (YYYY-MM-DD)
B. Transform them to a different format
C. Parse and validate them before returning
D. Other (please describe)

**Recommended:** A — Return dates as-is from the CSV. The tests expect "2026-12-07" format, and the CSV already stores dates this way.

[Answer]: A — Return dates as-is from the CSV. The tests expect "2026-12-07" format, and the CSV already stores dates this way.


---

## Question 2: Handling empty result sets
When an employee has no claims (like E999 in the tests), what should the tool return?

**Options:**
A. Empty JSON list `[]`
B. Null
C. An error message
D. Other (please describe)

**Recommended:** A — Return an empty list. The test `test_an_unknown_employee_gets_no_claims` expects `[]`, which is the natural JSON representation of "no results".

[Answer]: 
A — Return an empty list. The test `test_an_unknown_employee_gets_no_claims` expects `[]`, which is the natural JSON representation of "no results".
---

## Question 3: Reading the CSV file
Where should the CSV file be read from?

**Options:**
A. `data/expense_claims.csv` relative to the project root (where server.py runs)
B. Use an absolute path
C. Load it once when the server starts
D. Other (please describe)

**Recommended:** A — Relative path from project root. The mcp_runtime.py sets `cwd=str(PROJECT_FOLDER)`, so the server runs from the project root. Following the pattern of the existing code, reading the file on each call keeps the tool simple.

[Answer]:  Return as numbers. The description says "amounts in rupees" to tell the model what currency, but JSON naturally represents amounts as numbers. The tests don't check this explicitly, but numeric data should stay numeric

---

## Question 4: Amount field format
The CSV has amounts like `650`, `4200`. Should they be returned as:

**Options:**
A. Numbers (integers) as parsed from CSV
B. Strings exactly as in CSV
C. Formatted with currency symbol (₹4200)
D. Other (please describe)

**Recommended:** A — Return as numbers. The description says "amounts in rupees" to tell the model what currency, but JSON naturally represents amounts as numbers. The tests don't check this explicitly, but numeric data should stay numeric.

[Answer]: A — Return as numbers. The description says "amounts in rupees" to tell the model what currency, but JSON naturally represents amounts as numbers. The tests don't check this explicitly, but numeric data should stay numeric.

---

## Question 5: Error logging
When a call has no asker_id in _meta, should the error be logged before raising?

**Options:**
A. Log the error to stderr, then raise the exception
B. Just raise the exception without logging
C. Log but don't raise
D. Other (please describe)

**Recommended:** A — Log first, then raise. Following the pattern of search_handbook which logs the successful call, logging the error helps debugging while the exception ensures the test passes.

[Answer]: A — Log first, then raise. Following the pattern of search_handbook which logs the successful call, logging the error helps debugging while the exception ensures the test passes.

---

## Question 6: Sorting by date
"Newest first" means sorting by which date field?

**Options:**
A. expense_date (when the expense occurred)
B. submitted_on (when the claim was filed)
C. claim_id (assuming they're sequential)
D. Other (please describe)

**Recommended:** B — Sort by submitted_on descending. For E012's claims, submitted_on shows EXP-0031 on 2026-12-02 and EXP-0027 on 2026-11-21, and the test expects ["EXP-0031", "EXP-0027"], confirming newest submission first.

[Answer]: 
b. expense_date (when the expense occurred)
---

## Assumptions

1. **CSV structure is stable**: The CSV columns won't change, and all required fields (claim_id, employee_id, expense_date, vendor, category, amount, status, submitted_on) are always present.

2. **No CSV parsing errors**: The data/expense_claims.csv is well-formed and doesn't need error handling for malformed rows.

3. **Employee ID matching is exact**: No case-insensitive matching or trimming is needed; "E017" matches "E017" only.

4. **All claims are returned**: No pagination or limit on the number of claims returned for one employee.

5. **Status filtering not required**: The tool returns claims in all statuses (pending, approved, rejected), not just one status.

6. **decided_by can be empty**: The decided_by field may be empty (like for pending claims), and that's fine to return as an empty string.

