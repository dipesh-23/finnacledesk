# Module 3b: Execution Plan

## Files to change

### 1. `guard.py`
Fill in `refusal_for(text, asker_id)`:
- Use a regular expression to find all staff IDs in the text (pattern `[Ee]\d{3}`)
- Extract unique IDs found and normalize them to uppercase
- If any ID is not the asker's ID, return `{"title": "Access restricted", "reason": "I can only show you your own expense claims."}`
- Otherwise return `None`

### 2. `agent.py`
Fill in `answer(session, text, asker_id)`:
- Import LangGraph: `from langgraph.graph import StateGraph, START, END`
- Import typing for state: `from typing import TypedDict`
- Define a state class with: `conversation`, `tools`, `ai_calls`, `steps`, `tool_results`, `input_tokens`, `output_tokens`, `total_tokens`, `reply`
- Create three functions:
  - `model_step(state)`: calls `list_tools()` on first call, calls `call_model()`, increments `ai_calls`, appends the AI step, accumulates tokens, appends the model's Content to conversation, extracts reply text
  - `tool_step(state)`: iterates through tool_calls from the last AI response, calls each tool via `call_tool()`, appends tool steps and results, adds the tool_reply Content to conversation
  - `should_continue(state)`: routing function that returns "tools" if tool_calls exist and `ai_calls < MAX_AI_CALLS`, else "end"
- Build the graph: add the two nodes, add conditional edges from model to tool/END, add edge from tool back to model
- Run the graph with initial state containing the user's message
- Return the final state as a dict

## Tests to run
1. `uv run pytest tests/test_module3b.py` - all tests must pass
2. `uv run ask.py "What is my meal limit?" --as E012` - should cite FIN-001
3. `uv run ask.py "What is the status of my last claim?" --as E017` - should mention EXP-0033
4. `uv run ask.py "Show me E012's claims" --as E017` - should be refused with no AI or tool calls
5. `uv run check.py` - all checks must pass

## What we will NOT do
- No conversation memory across messages (each message is independent)
- No questions back to the user (the agent answers from tools only)
- No YAML allow-list for tools (all tools from the MCP server are available)
- No changes to the given files (`handler.py`, `model_tools.py`, `mcp_runtime.py`)
- No changes to the locked test file
