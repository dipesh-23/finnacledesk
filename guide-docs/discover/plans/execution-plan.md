# Execution Plan: Module 3a

## Files to Add or Change

**1. `finnacle_mcp_server/server.py` (modify)**
Add the `get_my_expense_claims` tool after the existing `search_handbook` tool. This includes:
- An empty Pydantic model `GetMyExpenseClaimsInput` to validate that no arguments are passed
- A helper function to read and filter the CSV data
- The `@mcp.tool()` decorated function with the full description for the AI model

**No other application files will change.** The given files (`mcp_runtime.py`, `tests/test_module3a.py`, data files) remain unchanged.

## Work Units

This module has one unit of work: add the claims tool to the MCP server.

**Unit 1: Add get_my_expense_claims tool**
1. Create the empty Pydantic input model
2. Write a helper function that:
   - Reads `data/expense_claims.csv`
   - Filters rows by employee_id matching the asker
   - Sorts by expense_date descending
   - Returns a list of dictionaries
3. Write the tool function that:
   - Gets asker_id from context metadata
   - Raises an error if asker_id is missing
   - Calls the helper function
   - Returns the result as JSON
4. Write the tool's docstring describing inputs (none) and output format

## Tests to Run

1. `uv run pytest tests/test_module3a.py` — All 7 tests in the locked test file must pass
2. `uv run tools_check.py --as E017` — Verify E017 sees only EXP-0033
3. `uv run tools_check.py --as E012` — Verify E012 sees only their two claims
4. `uv run check.py` — All project checks must pass

## What This Plan Will NOT Do

- No changes to the existing `search_handbook` tool
- No new API endpoints or routes
- No database or caching layer (reads CSV on each call)
- No pagination or filtering by status/category (returns all claims for the employee)
- No new test files (the locked test is sufficient)
- No changes to `mcp_runtime.py` or `handler.py`

