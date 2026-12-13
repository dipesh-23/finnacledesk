# Module 3b: Code Generation Plan

## Step 1: Implement guard.refusal_for() in guard.py
- [x] Import `re` for regular expressions
- [x] Define the staff ID pattern: `[Ee]\d{3}` (E or e, followed by exactly 3 digits)
- [x] Find all matches in the text with `re.findall()`
- [x] Normalize found IDs to uppercase
- [x] Convert to a set to get unique IDs
- [x] Check if any ID is different from the asker's ID (normalized)
- [x] Return `{"title": "Access restricted", "reason": "I can only show you your own expense claims."}` if another ID found
- [x] Return `None` otherwise

## Step 2: Import dependencies in agent.py
- [x] Import `TypedDict` from `typing`
- [x] Import `StateGraph`, `START`, `END` from `langgraph.graph`
- [x] Import functions from `model_tools`: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`
- [x] Import `types` from `google.genai` for Content objects
- [x] Keep the existing `MAX_AI_CALLS = 4`

## Step 3: Define the State TypedDict
- [x] Create `State` class inheriting from `TypedDict`
- [x] Add fields: `conversation` (list), `tools` (list), `ai_calls` (int), `steps` (list), `tool_results` (list), `input_tokens` (int), `output_tokens` (int), `total_tokens` (int), `reply` (str)

## Step 4: Implement model_step(state)
- [x] Check if `tools` is empty; if so, call `await list_tools(session)` and store in state (session needs to be accessible)
- [x] Call `await call_model(state["conversation"], state["tools"])`
- [x] Increment `state["ai_calls"]` by 1
- [x] Append `ai_step(state["ai_calls"], result)` to `state["steps"]`
- [x] Accumulate tokens: add result's input/output/total to state's counters
- [x] Append result's `content` (the Content object) to `state["conversation"]`
- [x] If `result["text"]` is not empty, store it in `state["reply"]`
- [x] Store `result["tool_calls"]` somewhere accessible to the routing function (add to state as `last_tool_calls`)
- [x] Return state

## Step 5: Implement tool_step(state)
- [x] Get `last_tool_calls` from state
- [x] For each tool call, call `await call_tool(session, call.name, call.args, asker_id)` wrapped in try/except
- [x] Track the time for each tool call
- [x] Append `tool_step(call.name, result_or_exception, seconds)` to `state["steps"]`
- [x] Append `{"name": call.name, "data": result_or_exception}` to `state["tool_results"]`
- [x] Build list of `(call, result_or_exception)` tuples
- [x] After all tools, call `tool_reply(calls_and_results)` and append to `state["conversation"]`
- [x] Clear `state["last_tool_calls"]` to empty list
- [x] Return state

## Step 6: Implement should_continue(state) routing function
- [x] Check if `state["last_tool_calls"]` is non-empty AND `state["ai_calls"] < MAX_AI_CALLS`
- [x] If both true, return `"tools"`
- [x] Otherwise return `"end"`

## Step 7: Build and run the LangGraph
- [x] Create `StateGraph(State)`
- [x] Add node `"model"` with `model_step`
- [x] Add node `"tools"` with `tool_step`
- [x] Add edge from `START` to `"model"`
- [x] Add conditional edge from `"model"` using `should_continue`: `"tools"` goes to `"tools"`, `"end"` goes to `END`
- [x] Add edge from `"tools"` back to `"model"`
- [x] Compile the graph
- [x] Create initial state with user's message as a Content object in `conversation`, empty lists for steps/tool_results/tools, zeros for counters, empty string for reply, empty list for last_tool_calls
- [x] Run the graph with `await graph.ainvoke(initial_state)`
- [x] Return the final state as a dict (extract the needed fields)

## Step 8: Handle session and asker_id scope
- [x] Since `model_step` and `tool_step` need access to `session` and `asker_id`, but LangGraph nodes only receive `state`, we need to structure `answer()` to make these accessible
- [x] Option: define the step functions inside `answer()` so they can access `session` and `asker_id` from the closure
- [x] This is the cleanest approach for this module

## Step 9: Run tests
- [x] Run `uv run pytest tests/test_module3b.py` and verify all pass
- [x] Run the three manual tests with `ask.py`
- [x] Run `uv run check.py`
