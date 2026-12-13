# Requirements: Module 3a — get_my_expense_claims tool

## Goal

Add a secure tool to the MCP server that lets an employee retrieve their own expense claims. The tool enforces data isolation: each employee sees only their own claims, and the AI model has no ability to request another employee's data.

## Functional Requirements

**FR1: Return filtered claims**
The tool returns all expense claims where the employee_id matches the asker's ID, reading data from `data/expense_claims.csv`. Each claim includes: claim_id, employee_id, expense_date (YYYY-MM-DD), vendor, category, amount (rupees as a number), status, decided_by, and submitted_on (YYYY-MM-DD).

**FR2: Sort newest first**
Claims are sorted by expense_date in descending order (most recent expense first).

**FR3: No model-controlled inputs**
The tool accepts zero arguments. A Pydantic model with no fields validates the empty input, ensuring the AI model cannot specify which employee's claims to retrieve.

**FR4: Read asker from system context**
The tool reads who is asking from `ctx.request_context.meta.asker_id` using `getattr()`, never from the model's arguments. If no asker_id is present, the tool raises an error stating the asker is missing.

**FR5: Handle empty results**
If the asker has no claims, or the asker_id doesn't match any employee, return an empty JSON list `[]`.

## Guardrails

**G1: Data isolation is enforced by the system**
An employee can never retrieve another employee's claims. The tool reads the asker_id from the request metadata set by the desk (`mcp_runtime.py`), which the AI model never sees or controls. This prevents the model from inadvertently requesting the wrong employee's data, regardless of how a question is phrased.

**G2: No output to stdout**
The MCP server communicates over standard output, so any print statement breaks the connection. All logging must use the logger (which writes to stderr).

**G3: No breaking changes**
The existing `search_handbook` tool continues to work. Only `server.py` changes; locked test files and given files remain unchanged.

## How Each Requirement Will Be Tested

- **FR1**: `test_an_employee_sees_only_their_own_claims` verifies E017 gets only EXP-0033. `test_each_claim_has_the_described_fields` checks all 8 fields are present with correct formats.
- **FR2**: `test_claims_come_newest_first` checks E012's claims return in order ["EXP-0031", "EXP-0027"], sorted by expense_date descending.
- **FR3**: `test_the_tool_takes_no_inputs` reads the tool's input schema and verifies it has no properties.
- **FR4**: `test_a_call_with_no_asker_is_refused` calls the tool without meta and expects an error mentioning "asker".
- **FR5**: `test_an_unknown_employee_gets_no_claims` verifies E999 (not in the data) gets an empty list.
- **G1**: Manual review of the code confirms asker_id comes from `ctx.request_context.meta` only. The success criteria commands (`tools_check.py --as E017` and `--as E012`) verify each employee sees only their own claims.
- **G2**: The tests will fail if anything prints to stdout (the MCP connection breaks).
- **G3**: `test_the_tool_exists` checks the tool is listed, implying the server starts successfully.

