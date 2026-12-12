# Requirements - Module 1: Gemini API Call

## Goal
Implement `call_gemini(message_text, system_instruction)` to reliably communicate with Google's Gemini API, handle transient failures through automatic retries, and return accurate token usage data for cost tracking and observability.

## Functional Requirements

### FR1: Successful API Call
**Requirement:** The function must call Gemini's API with the user's message and system instruction, returning the AI-generated reply text.

**Implementation:** Use `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))` to create a client, then call `client.models.generate_content()` with:
- `model=MODEL_NAME` (the predefined model identifier)
- `contents=message_text` (the user's question)
- `config=types.GenerateContentConfig(system_instruction=system_instruction)` (the desk's persona)

**Testing:** `test_it_returns_the_answer()` verifies the reply text is returned. Manual test with `ask.py` confirms real Gemini responds.

---

### FR2: Accurate Token Counts
**Requirement:** Return the exact token counts (input, output, total) from Gemini's response, never estimated or invented. These numbers drive LangSmith's cost calculation.

**Implementation:** Read from `response.usage_metadata`:
- `prompt_token_count` → returned as `input_tokens`
- `candidates_token_count` → returned as `output_tokens`  
- `total_token_count` → returned as `total_tokens`

**Testing:** `test_it_returns_the_real_token_counts()` verifies we extract and return the metadata exactly as Gemini provides it (12, 5, 17 in the fake). Manual test with `ask.py` shows non-zero real counts.

---

### FR3: Retry on Failure
**Requirement:** When Gemini's API call fails, automatically retry up to 3 attempts total, waiting progressively longer between attempts (1s, 2s, 4s max).

**Implementation:** Use tenacity's `@retry` decorator on a helper function that makes the actual API call, with:
- `stop_after_attempt(3)` - maximum 3 tries
- `wait_exponential(multiplier=1, min=1, max=4)` - wait 1s, 2s, 4s between retries

Retry any exception raised by `generate_content()` since the tests use generic RuntimeError.

**Testing:** `test_a_failure_is_retried()` verifies one failure followed by success results in 2 calls. `test_it_gives_up_after_three_attempts()` verifies we stop after 3 failed attempts and raise GeminiAPIError.

---

### FR4: Error Handling After Retries Exhausted
**Requirement:** If all 3 attempts fail, raise `GeminiAPIError` with a short message. The handler will convert this to a friendly user message.

**Implementation:** Let tenacity's retry mechanism exhaust, catch the final exception, and raise `GeminiAPIError("Gemini API failed after 3 attempts")`.

**Testing:** `test_it_gives_up_after_three_attempts()` verifies GeminiAPIError is raised when all retries fail.

---

### FR5: Timing Measurement
**Requirement:** Return the total duration (in seconds) from start to finish, including all retry attempts and wait times.

**Implementation:** Capture `time.time()` at the beginning of `call_gemini()` and at the end, return the difference. This measures wall-clock time for the entire operation.

**Testing:** `test_it_reports_how_long_the_call_took()` verifies a numeric duration >= 0 is returned.

---

### FR6: Return Format
**Requirement:** Return a dictionary with three keys: `reply`, `usage_metadata`, and `duration`.

**Implementation:**
```python
{
    "reply": response.text if response.text else "",
    "usage_metadata": {
        "input_tokens": response.usage_metadata.prompt_token_count,
        "output_tokens": response.usage_metadata.candidates_token_count,
        "total_tokens": response.usage_metadata.total_token_count
    },
    "duration": end_time - start_time
}
```

**Testing:** All tests verify this structure. `handler.py` depends on this exact format.

---

## Guardrails

### G1: API Key Security
**What must never happen:** The Gemini API key must never be printed to console, logged to files, or written into any code file.

**How code enforces it:** 
- Key is read only via `os.getenv("GEMINI_API_KEY")` from the `.env` file
- No logging statements in `call_gemini()` that would expose the key
- The key is passed directly to `genai.Client()` with no intermediate variables that might be logged

**Testing:** 
- Review: No print/log statements in the implementation
- Pre-commit check: `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` finds nothing staged

---

### G2: LangSmith Tracing Preservation
**What must never happen:** The `@traceable` decorator above `call_gemini()` must remain intact so LangSmith can record tokens and cost.

**How code enforces it:**
- Do not modify or remove the `@traceable(run_type="llm", ...)` line
- Keep `call_gemini()` as the outer function that gets traced
- Use a helper function for the retry logic so the decorator still wraps the full operation

**Testing:** Visual inspection that the `@traceable` line is unchanged. LangSmith dashboard shows calls when tests run with tracing enabled.

---

### G3: No Changes to Given Files
**What must never happen:** The locked test file `tests/test_module1.py` and the given files (`handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`) must not be modified.

**How code enforces it:** Only `gemini_client.py` is edited (the body of `call_gemini()` function only).

**Testing:** Git diff shows only `gemini_client.py` changed (plus new guide-docs).

---

## Testing Strategy

### Unit Tests (tests/test_module1.py)
All tests use a fake Gemini client, so no API key is required:
- Happy path: returns answer, token counts, duration
- Configuration: sends correct model, message, system instruction  
- Retry success: one failure then success = 2 calls
- Retry exhaustion: 3 failures = raises GeminiAPIError with 3 attempts
- Live test: skipped unless RUN_LIVE=1 is set

### Integration Tests
- `uv run ask.py "What is FinnacleDesk?" --as E012`: Real Gemini call returns reply with actual token counts > 0
- `uv run check.py`: All 7 checks pass, including Gemini API test and handler function test

### Manual Validation
- Chat page test via `POST /api/chat`: Returns reply, steps, and usage fields
- LangSmith dashboard: Shows traced calls with token counts and cost

---

## Success Criteria
1. `uv run pytest tests/test_module1.py` - all tests pass (live test skipped)
2. `uv run ask.py "What is FinnacleDesk?" --as E012` - prints reply with real token counts > 0  
3. `uv run check.py` - every line shows PASS

---

## Out of Scope for Module 1
- Multi-turn conversation history (Module 3)
- Image attachment support (future module)
- Streaming responses
- Custom retry strategies per error type
- Rate limiting or quota management
