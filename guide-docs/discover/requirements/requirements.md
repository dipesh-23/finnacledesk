# Requirements: Module 2 - RAG over the handbook

## Goal
Enable FinnacleDesk to answer Finance questions using the company's handbook instead of Gemini's general knowledge. The desk must show only verified sources so the Finance team can audit every answer.

## Functional Requirements

### FR1: Split handbook into searchable passages
The handbook must be split into 12 individual rule passages (one per rule) for indexing. Each passage contains:
- `rule_id`: The rule identifier (e.g., "FIN-001")
- `title`: The rule name (e.g., "Meals")
- `text`: The rule's content, from the end of its heading to the start of the next heading, with leading and trailing spaces trimmed
- `full_content`: The complete passage in format `"{rule_id} {title}\n\n{text}"` for embedding

**Test:** `split_into_rules()` returns exactly 12 rules, each with all four fields. FIN-001's text contains "2,500" (the meal limit) but not "FIN-003" (the next rule's ID).

### FR2: Find relevant passages by semantic similarity
Given a question, the system searches the index and returns the TOP_K (5) most relevant passages, ordered by relevance (best match first). Each result includes:
- All the passage's metadata (rule_id, title, text, source)
- A similarity score from 0 to 1, where 1 means nearly identical meaning

The score is calculated as `1 - cosine_distance`, clamped between 0 and 1 to handle floating-point edge cases.

**Test:** Searching "How many days do I have to claim?" returns passages with the closest match first, all scores between 0 and 1, and at most TOP_K results.

### FR3: Show only verified rule IDs as sources
When Gemini's reply cites rule IDs, the desk shows as sources only the IDs that the search actually found. Rule IDs are:
- Extracted from the reply using the pattern `\b[A-Z]+-\d{3}\b` (case-sensitive)
- Filtered to keep only IDs present in the search results
- Returned in the order the reply first mentions them (duplicates removed)

If Gemini invents a rule ID like "FIN-099" that wasn't in the search results, it never appears as a citation.

**Test:** Reply "Per FIN-099 and FIN-001, meals are covered" with search results containing only FIN-001 → citations show only FIN-001.

## Guardrails

### G1: Rules must not overlap
When splitting the handbook, each rule's text must stop at the next rule's heading. No rule should include content from another rule.

**How enforced:** `split_into_rules()` uses regex to find heading positions and extracts text between consecutive headings only.

**Test:** FIN-001's text does not contain "FIN-003" or any content from later rules.

### G2: Scores must stay in valid range
Similarity scores must always be between 0 and 1. Negative cosine distances (from floating-point precision) are clamped to 0.

**How enforced:** `search()` applies `max(0.0, min(1.0, 1 - distance))` to every score.

**Test:** All returned scores satisfy `0.0 <= score <= 1.0`.

### G3: Fabricated rule IDs are never shown
A rule ID that appears in Gemini's reply but not in the search results is never returned as a citation, preventing the desk from showing unverified or invented sources.

**How enforced:** `found_rule_ids()` checks each extracted ID against the passages list before including it.

**Test:** Made-up rule ID "FIN-099" in a reply does not appear in citations when passages contain only FIN-001 and FIN-003.

## Out of Scope
- Modifying the given helpers: download, embedding, `open_collection()`, `embed_question()`, `handler.py`
- Changing the locked test file `tests/test_module2.py`
- Implementing caching or optimization beyond basic functionality
- Handling malformed handbook formats or missing rule IDs
