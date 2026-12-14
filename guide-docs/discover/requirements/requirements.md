# Requirements: Module 5 - Signed Links and First Click Wins

## Goal
Implement four functions in `links.py` that enable secure manager approval links with cryptographic signatures and atomic decision recording. Links cannot be forged or altered, and only the first click counts when multiple decisions arrive.

## Functional Requirements

### FR1: HMAC-SHA256 Signature Generation
`sign(payload, key)` creates a signature over the payload string using HMAC-SHA256 with the given key.
- Input: payload (str), key (bytes, 32 bytes long)
- Output: 64-character lowercase hexadecimal string
- The payload is encoded as UTF-8 before hashing
- **Test:** `sign("EXP-0035.approve.1800172800", KEY)` returns `"c4cc7040613084bd8ff103de8d4a19e38484fc1427fd9ca78c7308e21764bf9c"` and different payloads or keys produce different signatures

### FR2: Token Creation
`make_token(claim_id, decision, expires_at, key)` builds a signed token.
- Input: claim_id (str), decision (str), expires_at (int Unix timestamp), key (bytes)
- Output: string in format `"claim_id.decision.expires_at.signature"`
- Example: `"EXP-0035.approve.1800172800.c4cc7040..."`
- **Test:** Token has exactly 4 dot-separated parts and starts with the claim_id and decision

### FR3: Token Validation
`check_token(token, key, now)` validates token format, signature, and expiry.
- Input: token (str), key (bytes), now (int Unix timestamp)
- Output: tuple `(outcome, claim_id, decision)` where outcome is `"ok"`, `"invalid"`, or `"expired"`
- Returns `("invalid", "", "")` when: wrong format (not 4 parts, claim_id doesn't match EXP-\d+ pattern, decision is not approve/reject, expiry is not 1-12 digits, signature is not 64 hex chars), or signature mismatch
- Returns `("expired", claim_id, decision)` when now >= expires_at (boundary: equal means expired)
- Returns `("ok", claim_id, decision)` when all checks pass
- Signatures compared using `hmac.compare_digest` (constant-time comparison prevents timing attacks)
- **Test:** Valid token returns ok; changed character, wrong key, bad format, or expiry returns invalid/expired

### FR4: Atomic Decision Recording
`record_decision(conn, claim_id, new_status)` records the manager's decision only if the claim is still waiting.
- Input: conn (sqlite3.Connection), claim_id (str), new_status (str, either "approved" or "rejected")
- Output: bool (True if this click was first, False if already decided or not waiting)
- Executes: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
- Row count determines result: 1 means first click (return True), 0 means already decided (return False)
- Does not commit; caller manages the transaction
- **Test:** First click returns True and updates the row; second click returns False and changes nothing; a claim not in manager_review status returns False

## Guardrails

### G1: Signature Timing Attack Prevention
**Risk:** Comparing signatures with `==` could leak information about partial matches through timing differences, allowing attackers to gradually construct valid signatures.
**Enforcement:** `check_token()` uses `hmac.compare_digest()` for signature comparison. This function takes constant time regardless of where signatures differ.
**Verification:** Code review confirms `hmac.compare_digest` is used, never `==` for signature comparison.

### G2: Race Condition Prevention
**Risk:** Two approval clicks at the same moment could both read "manager_review" status and both write a decision, allowing the second click to overwrite the first.
**Enforcement:** `record_decision()` uses one guarded UPDATE with `WHERE status = 'manager_review'` in the condition. The database ensures atomicity: only one UPDATE can match the condition.
**Verification:** Code review confirms no separate SELECT before UPDATE; the WHERE clause includes the status check.

### G3: Key Security
**Risk:** Logging or committing the secret key would expose it, allowing anyone to forge approval links.
**Enforcement:** Functions in `links.py` receive the key as a parameter but never print, log, or store it. The key file `data/approval.key` is in `.gitignore`.
**Verification:** Code review confirms no print/logging of key; git pre-commit check confirms `data/approval.key` never staged.

## Testing Strategy

All requirements tested by `tests/test_module5.py` (locked, no changes allowed):
- **Signature correctness:** Known payload produces expected HMAC-SHA256 hex output
- **Token format:** Created tokens have exactly 4 dot-separated parts
- **Valid token acceptance:** Well-formed token with correct signature returns "ok"
- **Invalid token rejection:** Changed characters, wrong key, bad format all return "invalid"
- **Expiry boundary:** Token where now >= expires_at returns "expired"
- **First click wins:** First call to `record_decision` returns True and updates status
- **Second click rejected:** Second call returns False and status unchanged
- **Non-waiting claims:** Claims not in manager_review status are never changed

Integration testing via `approvals.py` commands:
- `uv run approvals.py list` shows waiting claims with valid links
- `uv run approvals.py decide "<link>"` records first decision, rejects second

All existing tests must still pass: `uv run pytest`

Code quality: `uv run check.py` (style, type hints, etc.)
