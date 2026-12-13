# Code Generation Plan: Module 3a

## Steps

### Step 1: Create the empty Pydantic input model
- [x] Add `GetMyExpenseClaimsInput` class after the existing `SearchHandbookInput` model
- [x] Make it inherit from `BaseModel` with no fields
- [x] Add a docstring: "The checked input of get_my_expense_claims. No fields: the tool takes no arguments."

**Why:** This model validates that the AI model passes no arguments, preventing it from specifying which employee's claims to retrieve. Following the same pattern as `SearchHandbookInput`.

### Step 2: Write the helper function to read and filter claims
- [x] Add function `_get_expense_claims_for(employee_id: str) -> list[dict]` before the tool decorator
- [x] Read `data/expense_claims.csv` using Python's csv.DictReader
- [x] Filter rows where `row["employee_id"] == employee_id`
- [x] Convert amount to int (it's a numeric field)
- [x] Sort the filtered list by `expense_date` in descending order (newest first)
- [x] Return the list of dictionaries

**Why:** Separating data access from the tool function keeps the code clean and testable. The underscore prefix signals it's internal. DictReader gives us dictionaries with the CSV headers as keys.

### Step 3: Write the tool function
- [x] Add `@mcp.tool()` decorator
- [x] Define function signature: `def get_my_expense_claims(ctx: Context) -> str:`
- [x] Get asker_id: `asker_id = getattr(ctx.request_context.meta, "asker_id", None)`
- [x] If asker_id is None, raise `ValueError("No asker_id in request context. Cannot retrieve claims without knowing who is asking.")`
- [x] Log the call: `logger.info("get_my_expense_claims called by %s", asker_id)`
- [x] Call the helper: `claims = _get_expense_claims_for(asker_id)`
- [x] Return as JSON: `return json.dumps(claims, ensure_ascii=False)`

**Why:** This follows the exact pattern of `search_handbook`. We get the asker from metadata (not arguments), log to stderr via the logger, and return JSON. The error message explicitly mentions "asker" so the test can verify it.

### Step 4: Write the tool's docstring
- [x] Add docstring with three parts:
  - What the tool does: "Get the expense claims of the employee who is asking."
  - Input: "Takes no input. The employee is identified from the system context."
  - Output: "Returns: a JSON list of expense claims, newest first. Each claim has claim_id, employee_id, expense_date (YYYY-MM-DD), vendor, category, amount (in rupees), status, decided_by, and submitted_on (YYYY-MM-DD)."

**Why:** The AI model reads this docstring to understand what the tool does. It must clearly state "no input" and describe each output field with its format, so the model knows when to use the tool and what data it provides.

### Step 5: Import csv module
- [x] Add `import csv` at the top of the file with the other imports

**Why:** We need csv.DictReader to parse the CSV file.

