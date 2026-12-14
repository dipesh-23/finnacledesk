# Code Generation Plan: Module 5

## Step 1: Add imports to links.py
- [x] Import `hmac` from Python standard library
- [x] Import `hashlib` from Python standard library  
- [x] Import `re` for regex pattern matching of claim IDs

## Step 2: Implement sign() function
- [x] Take payload (str) and key (bytes) as parameters
- [x] Encode payload as UTF-8 bytes: `payload.encode('utf-8')`
- [x] Create HMAC object using `hmac.new(key, payload_bytes, hashlib.sha256)`
- [x] Return the hex digest in lowercase: `h.hexdigest()`
- [x] Verify return type is str with 64 hex characters

## Step 3: Implement make_token() function
- [x] Take claim_id (str), decision (str), expires_at (int), key (bytes) as parameters
- [x] Build the payload: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Call `sign(payload, key)` to get the signature
- [x] Return the complete token: `f"{payload}.{signature}"`
- [x] Verify token has exactly 4 dot-separated parts

## Step 4: Implement check_token() function - Part A: Format validation
- [x] Split token by dots: `parts = token.split('.')`
- [x] Check if exactly 4 parts exist, if not return `("invalid", "", "")`
- [x] Extract: `claim_id, decision, expiry_str, signature = parts`
- [x] Validate claim_id matches pattern `^EXP-\d+$` using `re.match()`
- [x] Validate decision is either "approve" or "reject"
- [x] Validate expiry_str is 1-12 digits using `re.match(r'^\d{1,12}$', expiry_str)`
- [x] Validate signature is exactly 64 hexadecimal characters using `re.match(r'^[0-9a-f]{64}$', signature)`
- [x] If any validation fails, return `("invalid", "", "")`

## Step 5: Implement check_token() function - Part B: Signature verification
- [x] Reconstruct the payload: `payload = f"{claim_id}.{decision}.{expiry_str}"`
- [x] Compute expected signature: `expected_sig = sign(payload, key)`
- [x] Compare signatures using `hmac.compare_digest(signature, expected_sig)` (NOT `==`)
- [x] If signatures don't match, return `("invalid", "", "")`

## Step 6: Implement check_token() function - Part C: Expiry check
- [x] Convert expiry_str to int: `expires_at = int(expiry_str)`
- [x] Check if `now >= expires_at` (boundary: equal means expired)
- [x] If expired, return `("expired", claim_id, decision)`
- [x] Otherwise return `("ok", claim_id, decision)`

## Step 7: Implement record_decision() function
- [x] Take conn (sqlite3.Connection), claim_id (str), new_status (str) as parameters
- [x] Build SQL query: `UPDATE claims SET status = ?, decided_by = ? WHERE claim_id = ? AND status = ?`
- [x] Execute with parameters: `(new_status, "manager", claim_id, "manager_review")`
- [x] Store the cursor result: `cursor = conn.execute(...)`
- [x] Check row count: `cursor.rowcount`
- [x] Return `True` if rowcount is 1 (first click), `False` if rowcount is 0 (already decided)
- [x] Do NOT call `conn.commit()` - caller manages the transaction

## Step 8: Run tests
- [x] Run `uv run pytest tests/test_module5.py` and verify all pass
- [x] Run `uv run pytest` and verify all existing tests still pass
- [x] Run `uv run check.py` and verify code quality checks pass

## Step 9: Integration testing
- [x] Run `uv run approvals.py list` to see waiting claims with links
- [x] Copy an Approve link from the output
- [x] Run `uv run approvals.py decide "<approve-link>"` and verify "Decision recorded: approved"
- [x] Run the same command again and verify "Decision already recorded"

## Critical Reminders
- Use `hmac.compare_digest()` for signature comparison, NEVER `==`
- The guarded UPDATE includes `status = 'manager_review'` in WHERE clause
- Do NOT commit in `record_decision()` - the caller owns the transaction
- Handle all edge cases: empty strings, bad formats, missing parts
- All return types must match the docstrings exactly
