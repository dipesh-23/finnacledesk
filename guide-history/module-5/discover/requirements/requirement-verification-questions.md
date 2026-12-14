# Requirement Verification Questions: Module 5

## Question 1: Token expiry boundary behavior
When checking if a token is expired, should a token that expires exactly at the current time (expires_at == now) be considered expired or still valid?

**Options:**
- A. Expired (now is at or after expiry means expired)
- B. Valid (only after expiry means expired)
- C. Other (please describe)

**Recommended:** A
**Reason:** The test file shows `check_token(make_token("EXP-0035", "reject", NOW, KEY), KEY, NOW)[0] == "expired"`, which means when now equals expiry, the token is expired.

**[Answer]:A**

---

## Question 2: Invalid token return values
When a token is invalid (wrong format or signature mismatch), what should check_token return for claim_id and decision?

**Options:**
- A. Empty strings for both
- B. The parsed values from the token
- C. None for both
- D. Other (please describe)

**Recommended:** A
**Reason:** The docstring says "For 'invalid', return '' for claim_id and decision" and the test confirms this.

**[Answer]:A**

---

## Question 3: Claim ID validation
Should check_token validate that the claim_id matches the pattern "EXP-" followed by digits (like EXP-0035)?

**Options:**
- A. Yes, validate the pattern and reject tokens with invalid claim IDs
- B. No, accept any claim_id string in that position
- C. Other (please describe)

**Recommended:** A
**Reason:** The docstring explicitly says "wrong form: claim IDs look like EXP-0035" and the test file confirms this pattern.

**[Answer]:A**

---

## Question 4: Record decision return value meaning
When record_decision returns False, does this mean the claim was already decided (someone got there first) OR that the claim doesn't exist?

**Options:**
- A. It means the claim status is not 'manager_review' (either already decided or doesn't exist)
- B. It only means already decided; non-existent claims should raise an error
- C. Other (please describe)

**Recommended:** A
**Reason:** The test "a_claim_that_is_not_waiting_is_never_changed" shows that a claim with status='refused' returns False and doesn't change, so False means "not in manager_review status" for any reason.

**[Answer]:A**

---

## Assumptions

1. **HMAC encoding:** The payload for HMAC will be encoded as UTF-8 bytes before hashing.

2. **Signature format:** The signature will be lowercase hexadecimal (64 characters), as confirmed by the test checking `all(c in "0123456789abcdef" for c in sign("a", KEY))`.

3. **Token parsing:** A well-formed token has exactly 4 parts separated by dots. Any other format is invalid.

4. **Expiry format:** The expiry timestamp in the token is a string of 1-12 digits representing Unix timestamp (seconds since epoch), as shown in the TOKEN_PATTERN regex in approvals.py.

5. **Decision validation:** Valid decisions are only "approve" and "reject" (lowercase).

6. **Database transaction:** Since record_decision doesn't commit, the caller (approvals.py) manages the transaction boundary and can roll back if needed.

7. **No logging in links.py:** The four functions are pure logic with no side effects except the database UPDATE in record_decision.
