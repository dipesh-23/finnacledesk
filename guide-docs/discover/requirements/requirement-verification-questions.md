# Requirements Verification Questions - Module 2

## Questions

### 1. Rule text boundaries
When splitting rules, should the rule's text include the heading line itself (e.g., "### FIN-001 Meals"), or only the content below the heading?

**Options:**
A. Include the heading in the text field (text = "### FIN-001 Meals\n\nA meal for...")
B. Text field contains only the content below the heading (text = "A meal for...")
C. The heading goes in full_content but not in text
D. Other (please describe)

**Recommended:** B - The heading information is already captured in rule_id and title fields separately, so text should contain only the rule's content paragraph.

**Why:** The docstring says "A rule's text runs from the end of its heading to the start of the next heading", which means text starts after the heading ends.

[Answer]: B - The heading information is already captured in rule_id and title fields separately, so text should contain only the rule's content paragraph.

---

### 2. Score clamping for negative distances
If Chroma returns a negative cosine distance (which can happen with floating-point precision), should the score be clamped to 0?

**Options:**
A. Yes, clamp negative scores to 0.0
B. No, keep negative scores as-is
C. Raise an error if distance is negative
D. Other (please describe)

**Recommended:** A - The requirement states scores range from 0 to 1, so clamping makes sense.

**Why:** Keeps the score in the documented range and handles edge cases gracefully.

[Answer]: A - The requirement states scores range from 0 to 1, so clamping makes sense

---

### 3. Rule ID matching in found_rule_ids()
When searching for rule IDs in the reply text, should we match case-sensitively?

**Options:**
A. Case-sensitive only (FIN-001 matches, fin-001 does not)
B. Case-insensitive (FIN-001 and fin-001 both match)
C. Normalize both to uppercase before comparing
D. Other (please describe)

**Recommended:** A - The pattern RULE_ID expects uppercase letters, and Gemini has been instructed to cite with exact rule IDs.

**Why:** The handbook uses consistent uppercase format (FIN-001, AUTO-001), and the system instruction tells Gemini to cite with the exact format.

[Answer]:The pattern RULE_ID expects uppercase letters, and Gemini has been instructed to cite with exact rule IDs.

---

### 4. Duplicate rule ID citations
If Gemini mentions the same rule ID multiple times in a reply (e.g., "FIN-001... see also FIN-003... and FIN-001 again"), should we include it once or multiple times in the result?

**Options:**
A. Include each rule ID only once, in order of first mention
B. Include it each time it appears
C. Include once, ordered by relevance score
D. Other (please describe)

**Recommended:** A - The docstring says "in the order the reply first names them", which implies we track the first occurrence only.

**Why:** Avoids duplicate citations in the UI and matches the natural meaning of "first names them".

[Answer]:A - The docstring says "in the order the reply first names them", which implies we track the first occurrence only.

---

### 5. Empty passages list
If the passages list is empty in found_rule_ids(), should we return an empty list or handle it differently?

**Options:**
A. Return empty list []
B. Raise an error
C. Return None
D. Other (please describe)

**Recommended:** A - If no passages were found, no rule IDs can be validated.

**Why:** Simplest and most consistent with the function's purpose. handler.py already handles empty passages.

[Answer]:A - If no passages were found, no rule IDs can be validated

---

### 6. Whitespace in rule text
When extracting rule text, should we preserve all original whitespace, or normalize it (e.g., strip leading/trailing spaces, collapse multiple blank lines)?

**Options:**
A. Preserve all original whitespace exactly as in handbook
B. Strip leading and trailing whitespace only (the docstring says "with spaces trimmed")
C. Normalize whitespace (strip and collapse multiple blank lines to one)
D. Other (please describe)

**Recommended:** B - The docstring for split_into_rules() explicitly says "with spaces trimmed".

**Why:** Follows the specification exactly, removes accidental whitespace while keeping the text structure.

[Answer]:B - The docstring for split_into_rules() explicitly says "with spaces trimmed".

---

## Assumptions

1. **RULE_ID_PATTERN is accurate**: The given pattern `r'### \*\*([A-Z]+-\d{3}) (.+?)\*\*'` correctly matches all rule headings in the handbook after cleaning.

2. **Chroma query returns sorted results**: When we call `collection.query()`, it returns results sorted by distance (closest first), so we don't need to re-sort.

3. **One passage per rule**: Each rule appears exactly once in the handbook, so we don't need to handle merged or duplicate rules.

4. **Gemini cites with exact format**: When Gemini references rules, it uses the exact format (e.g., "FIN-001") as instructed, not variations like "fin-001" or "FIN 001".

5. **Search always returns results**: Even if the question is unrelated to the handbook, Chroma will return the TOP_K closest passages (they might just have low scores).

6. **No multiline rule IDs in replies**: When scanning the reply text for rule IDs, we can search the whole reply as one string without worrying about rule IDs split across lines.
