# Team conventions – mini-bank

These rules apply to every suggestion, chat answer and agent change in this repo.

## Money
- All monetary amounts are **integers in agorot** (1 ILS = 100 agorot). Parameter/field names end with `_agorot`.
- Never use `float` for money. Never use `Decimal` either – we standardised on int agorot.

## Errors
- Business-rule violations raise `TransferError(ErrorCode.<CODE>)` from `bank/errors.py`.
- Never raise bare `Exception`, `ValueError` or return `None`/`False` to signal a business error.
- When a new rule needs a new code, add it to the `ErrorCode` enum.

## Audit
- Every money movement attempt – successful **or rejected** – calls `audit.log_event(...)` from `bank/audit.py`.

## Time
- Never call `datetime.now()` / `date.today()` directly. Use the injected `clock` (`clock.now()`), so tests can control time.
- Business days and "today" are calculated in **Asia/Jerusalem** time.

## Tests
- pytest only. Test names: `test_<expected_behavior>_when_<condition>`.
- Every numeric limit gets three boundary tests: just below, exactly at, just above.
- Use the `fake_clock` and `audit_log` fixtures from `tests/conftest.py`.

## Style
- Small functions, type hints everywhere, no new third-party dependencies without approval.
