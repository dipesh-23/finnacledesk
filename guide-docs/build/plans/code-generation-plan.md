# Code Generation Plan: Module 2 - RAG over the handbook

## Step 1: Implement `split_into_rules()` in `build_index.py`
- [x] Find all rule headings using `RULE_ID_PATTERN.finditer(text)`
- [x] For each match, extract rule_id (group 1) and title (group 2)
- [x] Extract text from match end position to next match start (or end of text)
- [x] Strip leading and trailing whitespace from text
- [x] Build full_content as `f"{rule_id} {title}\n\n{text}"`
- [x] Return list of dicts with rule_id, title, text, full_content

## Step 2: Implement `search()` in `handbook_search.py`
- [x] Call `embed_question(question)` to get query embedding vector
- [x] Call `open_collection()` to get Chroma collection
- [x] Query collection: `collection.query(query_embeddings=[embedding], n_results=TOP_K)`
- [x] Extract results from query response (ids, distances, metadatas)
- [x] For each result, build passage dict with metadata fields plus score
- [x] Calculate score as `max(0.0, min(1.0, 1 - distance))` to clamp to [0, 1]
- [x] Return list of passage dicts (already sorted by Chroma)

## Step 3: Implement `found_rule_ids()` in `handbook_search.py`
- [x] Extract all rule IDs from reply using `RULE_ID.findall(reply)`
- [x] Build set of valid IDs from passages: `{p["rule_id"] for p in passages}`
- [x] Filter found IDs to keep only those in valid set
- [x] Remove duplicates while preserving order (track seen IDs in a set)
- [x] Return filtered list

## Step 4: Run unit tests
- [x] Run `uv run pytest tests/test_module2.py`
- [x] Verify all tests pass (live test skipped)
- [x] Fix any failures before proceeding

## Step 5: Build the index
- [x] Run `uv run build_index.py`
- [x] Verify output ends with "Rules indexed: 12"
- [x] Check that chroma_data/ directory is created

## Step 6: Run live tests
- [x] Run `uv run ask.py "What is my meal limit?" --as E012`
- [x] Verify FIN-001 is cited
- [x] Verify citations list only includes rules mentioned in reply
- [x] Run `uv run ask.py "What does rule FIN-099 say?" --as E012`
- [x] Verify no citation appears for FIN-099

## Step 7: Run code quality check
- [x] Run `uv run check.py`
- [x] Verify all checks pass

## Step 8: Create test report
- [x] Document all test results with real quoted output
- [x] Verify against module checklist
