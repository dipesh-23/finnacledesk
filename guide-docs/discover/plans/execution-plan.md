# Execution Plan: Module 5

## Files to Change

### 1. `links.py` (modify)
Implement the four empty functions:
- `sign()` - HMAC-SHA256 signature generation
- `make_token()` - Build the four-part signed token
- `check_token()` - Validate token format, signature, and expiry
- `record_decision()` - Atomic decision recording with guarded UPDATE

**Imports needed:** `hmac`, `hashlib`, `re` (for claim ID pattern validation)

## Implementation Order

1. **Implement `sign()`** - Foundation for all other functions
   - Import `hmac` and `hashlib`
   - Encode payload as UTF-8
   - Create HMAC-SHA256 digest
   - Return hexdigest (64 lowercase hex characters)

2. **Implement `make_token()`** - Builds on `sign()`
   - Format the first three parts: `f"{claim_id}.{decision}.{expires_at}"`
   - Call `sign()` on that string
   - Return the complete four-part token

3. **Implement `check_token()`** - Most complex, validates everything
   - Split token by dots, check for exactly 4 parts
   - Validate claim_id matches pattern `EXP-\d+`
   - Validate decision is "approve" or "reject"
   - Validate expiry is 1-12 digits
   - Validate signature is 64 hex characters
   - Reconstruct the payload and verify signature using `hmac.compare_digest`
   - Check expiry: return "expired" if `now >= int(expires_at)`
   - Return appropriate tuple for each case

4. **Implement `record_decision()`** - Database operation
   - Execute guarded UPDATE: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
   - Check `cursor.rowcount`: 1 means first click (return True), 0 means already decided (return False)
   - Do not commit

## Tests to Run

After implementation:
1. `uv run pytest tests/test_module5.py` - Module 5 specific tests
2. `uv run pytest` - All tests including earlier modules
3. `uv run approvals.py list` - Integration test showing waiting claims
4. `uv run approvals.py decide "<link>"` - Integration test recording decision
5. `uv run check.py` - Code quality checks

## What We Will Not Do

- Change any file other than `links.py`
- Modify the locked test file `tests/test_module5.py`
- Add logging or printing of the secret key
- Commit the transaction in `record_decision()` (caller owns it)
- Add extra validation beyond what the tests require
- Create new web pages or modify the approval workflow

## Success Criteria

Done when:
- All tests in `tests/test_module5.py` pass
- All existing tests still pass
- A waiting claim can be approved via terminal command
- Second approval attempt is rejected
- Code quality checks pass
