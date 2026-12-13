# Module 3b: Requirements Verification Questions

## Question 1: Staff ID pattern matching
When detecting staff IDs in the guard, should we match:

**A.** Only the exact pattern E followed by exactly 3 digits (E012, E017) ✓ **[Recommended]**
**B.** E followed by 2-4 digits to catch variations
**C.** E followed by any number of digits
**D.** Other (please describe)

**Why A:** The existing code and tests use 3-digit IDs consistently (E012, E017). Keeping it exact prevents false positives.

[Answer]:A:** The existing code and tests use 3-digit IDs consistently (E012, E017). Keeping it exact prevents false positives. use 3 to 4 digits 

---

## Question 2: Case sensitivity in staff ID detection
Should the guard treat staff IDs as:

**A.** Case-insensitive (e012 and E012 are both detected) ✓ **[Recommended]**
**B.** Case-sensitive (only E012 is detected, not e012)
**C.** Convert everything to uppercase before checking
**D.** Other (please describe)

**Why A:** The test explicitly checks both "E012" and "e012", and users might type either way in natural text.

[Answer]:A

---

## Question 3: Refusal message wording
What should the refusal message say when someone asks about another employee's claims?

**A.** A generic privacy message: "I can only show you your own expense claims." ✓ **[Recommended]**
**B.** A detailed explanation mentioning the specific ID they asked about
**C.** A stern warning about data access policies
**D.** Other (please describe)

**Why A:** Short, clear, and doesn't repeat potentially sensitive IDs back to the user.

[Answer]:A

---

## Question 4: Agent loop termination
When the agent reaches the 4 AI call limit, should it:

**A.** Return with an empty reply ("") and the steps that happened ✓ **[Recommended]**
**B.** Return with a message like "I need more steps to answer this"
**C.** Throw an error
**D.** Other (please describe)

**Why A:** The existing code in `handler.py` already handles empty replies by showing "I couldn't answer that here. Please contact the Finance team."

[Answer]:A

---

## Question 5: LangGraph state structure
What should the state object in the LangGraph contain?

**A.** conversation (list), tools (list), ai_calls (int), steps (list), tool_results (list), input_tokens (int), output_tokens (int), total_tokens (int), reply (str) ✓ **[Recommended]**
**B.** Only conversation and reply, compute the rest outside the graph
**C.** Full message history with metadata
**D.** Other (please describe)

**Why A:** The return dict from `agent.answer()` needs all these fields, and accumulating them in state is cleaner than computing afterward.

[Answer]:
A
---

## Question 6: Edge routing logic
The edge that decides where to go after the model step should route to:

**A.** Tool step if tool_calls exist AND ai_calls < MAX_AI_CALLS, otherwise END ✓ **[Recommended]**
**B.** Tool step if tool_calls exist (no call count check in edge, check in model step instead)
**C.** Always back to model after tools, check the limit in the model step
**D.** Other (please describe)

**Why A:** The edge is the natural place to enforce the loop limit, and checking both conditions together makes the logic clear.

[Answer]:
A
---

## Assumptions

1. The MCP session is already initialized when `agent.answer()` is called (passed in as parameter)
2. The `model_tools.py` functions work correctly as documented (they're given files)
3. Tool calls can fail, and we pass exceptions through as tool results (the test expects this)
4. The conversation starts with one user message; no prior history is in the conversation list
5. LangGraph 1.2.16 uses `StateGraph`, `START`, `END`, and `add_conditional_edges` as the main API
6. Each AI call returns usage metadata that we sum across all calls
