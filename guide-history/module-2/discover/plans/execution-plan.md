# Execution Plan: Module 2 - RAG over the handbook

## Files to Change

### 1. `build_index.py` - `split_into_rules()` function
**What:** Implement the function that splits the cleaned handbook text into 12 rule passages.

**How:** Use the given `RULE_ID_PATTERN` regex to find all rule headings. For each match, extract:
- `rule_id` from group 1 (e.g., "FIN-001")
- `title` from group 2 (e.g., "Meals")
- `text` from the content between this heading's end and the next heading's start (or end of file), with whitespace trimmed
- `full_content` as `f"{rule_id} {title}\n\n{text}"`

Return a list of dicts in handbook order.

### 2. `handbook_search.py` - `search()` function
**What:** Implement the function that finds the TOP_K most relevant passages for a question.

**How:** 
1. Call `embed_question(question)` to get the question vector
2. Call `open_collection()` to get the Chroma collection
3. Query the collection with `collection.query(query_embeddings=[embedding], n_results=TOP_K)`
4. Transform results into a list of passage dicts with rule_id, title, text, source (from metadata), and score (1 - distance, clamped to [0, 1])
5. Return the list (already sorted by Chroma, best first)

### 3. `handbook_search.py` - `found_rule_ids()` function
**What:** Implement the function that extracts and validates rule IDs from Gemini's reply.

**How:**
1. Use the given `RULE_ID` regex pattern to find all rule IDs mentioned in the reply
2. Build a set of valid rule IDs from the passages list
3. Filter the found IDs to keep only those in the valid set
4. Remove duplicates while preserving first-mention order
5. Return the filtered list

## Tests to Run

### Unit tests (no API key needed)
```bash
uv run pytest tests/test_module2.py
```
Expected: All tests pass except the live test (which is skipped)

### Build the index (requires GEMINI_API_KEY)
```bash
uv run build_index.py
```
Expected: Output ends with "Rules indexed: 12"

### Live question tests (requires GEMINI_API_KEY and built index)
```bash
uv run ask.py "What is my meal limit?" --as E012
uv run ask.py "What does rule FIN-099 say?" --as E012
```
Expected: First cites FIN-001, second shows no citation for FIN-099

### Code quality check
```bash
uv run check.py
```
Expected: All checks pass

## What We Will Not Do

- Change any given helpers: `download_handbook()`, `clean_markdown()`, `embed_passages()`, `build_index()` in `build_index.py`
- Modify `open_collection()` or `embed_question()` in `handbook_search.py`
- Touch `handler.py`, `main.py`, `ask.py`, `check.py`, or any files in `ui/`
- Alter the locked test file `tests/test_module2.py`
- Change the ChromaDB version (stays at 1.5.9)
- Add caching, optimization, or features beyond the three functions
- Create additional test files (unless we discover a gap during implementation)

## Order of Implementation

1. First: `split_into_rules()` - Foundation for indexing
2. Second: `search()` - Core retrieval functionality
3. Third: `found_rule_ids()` - Citation validation

This order ensures each function can be tested independently before moving to the next.
