# Requirements Verification Questions - Module 1

## Question 1: Retry behavior on different error types
When Gemini returns an error, should we retry all errors or only specific ones (like 503 overload, 429 rate limit)?

**Options:**
- A) Retry all exceptions from Gemini
- B) Retry only network/transient errors (503, 429, timeouts)
- C) Retry only specific Google API error codes
- D) Other (please describe)

**Recommended:** A - The tests use generic RuntimeError exceptions, suggesting we should retry any failure from the generate_content call.

[Answer]: The tests use generic RuntimeError exceptions, suggesting we should retry any failure from the generate_content call.

---

## Question 2: What to return when there's no text in the response
If Gemini returns a response but with no text content, should we return an empty string or raise an error?

**Options:**
- A) Return empty string "" for reply
- B) Raise GeminiAPIError 
- C) Retry the call as if it failed
- D) Other (please describe)

**Recommended:** A - The docstring says 'reply: the answer's text ("" if there is none)', so an empty string is the expected behavior.

[Answer]: The docstring says 'reply: the answer's text ("" if there is none)', so an empty string is the expected behavior.

---

## Question 3: Duration measurement scope
Should the duration include only the successful call, or the total time including all retry attempts?

**Options:**
- A) Only the final successful call duration
- B) Total time from first attempt to completion (including waits between retries)
- C) Sum of all API call durations (excluding wait times)
- D) Other (please describe)

**Recommended:** B - The docstring says "the seconds the call took, including any retries", so we measure wall-clock time from start to finish.

[Answer]: 
The docstring says "the seconds the call took, including any retries", so we measure wall-clock time from start to finish.
---

## Question 4: Error message in GeminiAPIError
What information should the GeminiAPIError message contain when all retries fail?

**Options:**
- A) Just "Gemini API failed after 3 attempts"
- B) Include the last error details
- C) Generic message like "Service unavailable"
- D) Other (please describe)

**Recommended:** A - The requirement says "raise GeminiAPIError with a short message", and handler.py provides a friendly user-facing message, so we just need to indicate the retry exhaustion.

[Answer]: 
The requirement says "raise GeminiAPIError with a short message", and handler.py provides a friendly user-facing message, so we just need to indicate the retry exhaustion.
---

## Question 5: Tenacity decorator vs manual retry
Should we use tenacity's @retry decorator or implement retry logic manually?

**Options:**
- A) Use @retry decorator on call_gemini()
- B) Use @retry decorator on a helper function that makes the actual API call
- C) Implement retry manually with a loop
- D) Other (please describe)

**Recommended:** B - Since we need to measure total duration including retries and preserve the @traceable decorator, wrapping the actual API call in a helper function with @retry keeps the code clean and meets all requirements.

[Answer]: 
 Since we need to measure total duration including retries and preserve the @traceable decorator, wrapping the actual API call in a helper function with @retry keeps the code clean and meets all requirements.

---

## Assumptions

1. **API key validation:** We assume the GEMINI_API_KEY is present in .env; we don't validate it exists before calling (the API call will fail if missing).

2. **Response structure:** We assume Gemini's response always has a `usage_metadata` attribute with the three token count fields, even if the call succeeds.

3. **Text extraction:** We assume `response.text` is the standard way to get the generated text from Gemini's response object.

4. **Timing precision:** We'll use Python's `time.time()` for duration measurement, which provides sufficient precision for API calls (seconds as a float).

5. **Thread safety:** We assume `call_gemini()` doesn't need to be thread-safe for Module 1, as it's called sequentially by the handler.
