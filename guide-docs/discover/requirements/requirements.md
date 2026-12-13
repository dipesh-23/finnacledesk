# Module 3b: Requirements

## Goal
Add two security-focused components to FinnacleDesk: a guard that blocks questions about other employees' data before any AI call, and an agent that uses a tool-calling loop with a hard limit to prevent runaway costs.

## Functional Requirements

### FR1: Guard blocks other employees' IDs
The guard function detects when a message contains a staff ID (pattern: E followed by 3 digits, case-insensitive) that is not the asker's own ID. It returns a refusal with a title and reason. Messages with no staff ID, or only the asker's own ID, return None and proceed to the agent.

**Test:** `test_the_guard_refuses_another_employees_id` checks "Show me E012's claims" from E017 is refused. `test_the_guard_lets_through_no_id_or_the_askers_own` checks "Show me E017's claims" from E017 passes.

### FR2: Agent uses a LangGraph loop
The agent is a LangGraph StateGraph with two nodes (model step and tool step) and one conditional edge. The model step calls Gemini with the conversation and available tools. If Gemini requests tools, the tool step calls each one through the MCP server and appends the results to the conversation. The edge routes back to the model after tool calls, or ends when Gemini gives a text reply or the call limit is reached.

**Test:** `test_the_agent_calls_the_tool_then_answers` runs a fake model that requests tools once, then answers, and checks the reply and tool results appear.

### FR3: Steps are returned in order
Each AI call and each tool call produces a step dict (from `ai_step()` and `tool_step()`). The steps list in the returned result shows them in the order they happened: AI call 1, tool calls, AI call 2, more tool calls, final AI call.

**Test:** `test_the_steps_are_in_the_order_they_happened` checks the kinds are `["ai", "tool", "ai"]`.

### FR4: Token usage is summed
Each AI call returns `usage_metadata` with input, output and total tokens. The agent sums these across all calls and returns the totals.

**Test:** `test_the_tokens_are_added_up` checks that two AI calls with 100 input and 20 output each result in 200 input, 40 output, 240 total.

## Guardrails (enforced in code)

### GR1: Refused messages never reach the AI model
The guard runs before `agent.answer()` is called. If it returns a refusal, `handler.py` stops immediately and returns the refusal, with one "refusal" step. No AI call and no tool call happen.

**How enforced:** The guard is a pure function with no AI calls; `handler.py` checks its return before calling the agent.

**Test:** `test_a_refused_message_makes_no_ai_call_and_no_tool_call` runs "Show me E012's claims" from E017 and checks `model.calls == 0` and steps contain only `["refusal"]`.

### GR2: Agent stops after 4 AI calls
The routing edge checks `state["ai_calls"] < MAX_AI_CALLS` before sending work back to the model. When the limit is reached, the graph ends, even if Gemini is still requesting tools. This prevents a confused or malicious model from looping indefinitely.

**How enforced:** `MAX_AI_CALLS = 4` is a constant; the edge checks it before each model call; the model step increments `ai_calls` in state.

**Test:** `test_the_agent_stops_after_four_ai_calls` uses a fake model that always requests tools (100 times) and checks that `model.calls <= 4` and `result["ai_calls"] <= 4`.

## What This Module Delivers
Two filled functions: `guard.refusal_for()` in `guard.py` and `agent.answer()` in `agent.py`. The agent uses helpers from `model_tools.py` and returns a dict with reply, steps, ai_calls, token counts and tool_results.
