# Execution Plan - Module 1

## Overview
This module implements the `call_gemini()` function body in `gemini_client.py`. All other files remain unchanged. The work is a single unit: one function implementation with retry logic, timing, and proper return structure.

## Files to Change

### 1. gemini_client.py
**What changes:** Fill in the body of the `call_gemini(message_text, system_instruction)` function (currently raises NotImplementedError).

**What stays the same:**
- All imports at the top
- The `MODEL_NAME` constant
- The `GeminiAPIError` class definition
- The `@traceable` decorator line above `call_gemini()`
- The function signature and docstring

**Changes needed:**
1. Create a helper function `_make_api_call()` that wraps the actual `genai.Client().models.generate_content()` call
2. Add `@retry` decorator to the helper with `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`
3. In `call_gemini()`: capture start time, call the helper, capture end time
4. Extract token counts from `response.usage_metadata`
5. Build and return the dict with `reply`, `usage_metadata`, and `duration`
6. Catch exceptions after retries exhausted and raise `GeminiAPIError`

**Lines affected:** Approximately lines 29-37 (the NotImplementedError and surrounding area)

---

## Tests to Write

**No new test files needed.** The existing `tests/test_module1.py` is locked and complete. All 7 tests will pass once implementation is done:

1. ✓ `test_it_returns_the_answer` - verifies reply text
2. ✓ `test_it_returns_the_real_token_counts` - verifies token metadata extraction
3. ✓ `test_it_sends_the_question_and_the_instruction` - verifies API call parameters
4. ✓ `test_it_reports_how_long_the_call_took` - verifies duration is numeric
5. ✓ `test_a_failure_is_retried` - verifies retry on failure
6. ✓ `test_it_gives_up_after_three_attempts` - verifies 3-attempt limit
7. ⊗ `test_live_gemini_answers` - skipped unless RUN_LIVE=1 (optional live test)

---

## Validation Steps

### Unit Tests
```bash
uv run pytest tests/test_module1.py
```
Expected: All 6 tests pass, 1 skipped (live test)

### CLI Integration Test
```bash
uv run ask.py "What is FinnacleDesk?" --as E012
```
Expected: JSON output with `reply`, `steps`, and `usage` showing real token counts > 0

### Full System Check
```bash
uv run check.py
```
Expected: 7/7 checks pass:
1. Environment Settings
2. Chat Page (GET /)
3. Employees Endpoint (GET /api/employees)
4. Chat Endpoint (POST /api/chat)
5. Gemini API
6. LangSmith Tracing
7. Handler Function

### Manual Chat Page Test
```bash
# Start server
uv run uvicorn main:app --host 127.0.0.1 --port 8000

# Test endpoint (in another terminal)
curl -X POST http://127.0.0.1:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello","employee_id":"E012","history":[],"image":null,"image_mime":null}'
```
Expected: JSON with `reply`, `steps`, `usage`

---

## What We Will NOT Do

❌ **No changes to existing files** except `gemini_client.py`
- `handler.py` - already correctly handles GeminiAPIError
- `main.py` - server routes are complete
- `ask.py` - CLI tool is ready
- `check.py` - validation script is complete
- `tests/test_module1.py` - locked test file
- `ui/` - frontend files unchanged

❌ **No new features beyond requirements**
- No streaming responses
- No conversation history handling (Module 3)
- No image support (future module)
- No custom error handling per error type
- No rate limiting or quota management

❌ **No additional test files**
- Existing tests are comprehensive
- If we want extra tests, we'd create a new file (but not needed for Module 1)

---

## Estimated Effort
- Implementation: ~30 lines of code
- Testing: Use existing test suite
- Validation: 4 quick checks (pytest, ask.py, check.py, manual curl)

This is a single-unit change with clear boundaries and comprehensive tests already in place.
