# Code Generation Plan - Module 1

## Goal
Implement the body of `call_gemini(message_text, system_instruction)` in `gemini_client.py` with retry logic, timing, and proper error handling.

## Implementation Steps

### Step 1: Create the helper function with retry decorator
- [x] Define `_make_api_call(message_text, system_instruction)` helper function above `call_gemini()`
- [x] Add `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))` decorator to the helper
- [x] Inside the helper: create Gemini client with `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- [x] Call `client.models.generate_content(model=MODEL_NAME, contents=message_text, config=types.GenerateContentConfig(system_instruction=system_instruction))`
- [x] Return the response object

**Why a helper?** The `@retry` decorator needs to wrap the actual API call so it can retry on failure. We keep `call_gemini()` as the outer function so the `@traceable` decorator captures the entire operation including retries.

---

### Step 2: Implement the main call_gemini() function body
- [x] Remove the `raise NotImplementedError(...)` line
- [x] Import `time` module at the top (already imported, verify)
- [x] Capture start time: `start_time = time.time()`
- [x] Wrap the helper call in try-except block

**Why measure at this level?** We want the total duration including all retry attempts and wait times between them.

---

### Step 3: Handle successful response
- [x] Inside the try block: call `response = _make_api_call(message_text, system_instruction)`
- [x] Capture end time: `end_time = time.time()`
- [x] Extract reply text: `reply_text = response.text if response.text else ""`
- [x] Build the return dictionary with three keys:
  - `"reply": reply_text`
  - `"usage_metadata"`: dict with `input_tokens`, `output_tokens`, `total_tokens` from `response.usage_metadata`
  - `"duration": end_time - start_time`
- [x] Return the dictionary

**Why check if response.text exists?** The docstring says return "" if there is none, so we handle the edge case of an empty response.

---

### Step 4: Handle retry exhaustion
- [x] Add except block for `Exception as e` (tenacity raises RetryError when retries exhausted)
- [x] Capture end time in the except block too: `end_time = time.time()` (for consistency, though we'll raise an error)
- [x] Raise `GeminiAPIError("Gemini API failed after 3 attempts")`

**Why catch all exceptions?** The tests use generic RuntimeError, and tenacity wraps exceptions in RetryError. We want to catch whatever comes through after retries are done and convert it to our custom error.

---

### Step 5: Verify implementation details
- [x] Confirm `@traceable` decorator line above `call_gemini()` is unchanged
- [x] Confirm all imports are present: `time`, `genai`, `types`, `tenacity` decorators
- [x] Confirm `MODEL_NAME` constant is used (not hardcoded model string)
- [x] Confirm no print statements or logging that might expose the API key
- [x] Confirm the helper function is defined before `call_gemini()` so it's in scope

---

## Code Structure Preview

```python
# Helper function with retry logic
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))
def _make_api_call(message_text: str, system_instruction: str):
    """Make the actual API call to Gemini. Retried by tenacity on failure."""
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=message_text,
        config=types.GenerateContentConfig(system_instruction=system_instruction)
    )
    return response


# Main function (keeps @traceable decorator)
@traceable(run_type="llm", name="gemini_call",
           metadata={"ls_provider": "google_genai", "ls_model_name": MODEL_NAME})
def call_gemini(message_text: str, system_instruction: str) -> dict:
    """Ask Gemini one question and return its answer with the real token counts.
    
    [docstring stays unchanged]
    """
    start_time = time.time()
    
    try:
        response = _make_api_call(message_text, system_instruction)
        end_time = time.time()
        
        reply_text = response.text if response.text else ""
        
        return {
            "reply": reply_text,
            "usage_metadata": {
                "input_tokens": response.usage_metadata.prompt_token_count,
                "output_tokens": response.usage_metadata.candidates_token_count,
                "total_tokens": response.usage_metadata.total_token_count
            },
            "duration": end_time - start_time
        }
    
    except Exception as e:
        end_time = time.time()
        raise GeminiAPIError("Gemini API failed after 3 attempts")
```

---

## Testing After Each Step

After Step 5 (complete implementation):
1. Run `uv run pytest tests/test_module1.py` - should see 6 passed, 1 skipped
2. Run `uv run ask.py "What is FinnacleDesk?" --as E012` - should get reply with token counts
3. Run `uv run check.py` - should see 7/7 PASS

---

## Checklist Verification

✓ The call uses `genai.Client(...).models.generate_content(model=MODEL_NAME, contents=..., config=types.GenerateContentConfig(system_instruction=...))`
✓ The retry allows 3 attempts in all, with a growing wait (tenacity's `stop_after_attempt(3)` and `wait_exponential`)
✓ The given `@traceable` line above `call_gemini()` stays as it is

---

## Estimated Lines of Code
- Helper function with decorator: ~8 lines
- Main function body: ~20 lines
- Total: ~28 lines (matches execution plan estimate of ~30 lines)
