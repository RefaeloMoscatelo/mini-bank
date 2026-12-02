from datetime import datetime, timedelta

import pytest

from bank import audit
from bank.accounts import Account, AccountRepository
from bank.clock import BANK_TZ
from bank.transfers import TransferService


class FakeClock:
    def __init__(self, start: datetime) -> None:
        self._now = start

    def now(self) -> datetime:
        return self._now

    def set(self, value: datetime) -> None:
        self._now = value

    def advance(self, **kwargs: float) -> None:
        self._now += timedelta(**kwargs)


@pytest.fixture
def fake_clock() -> FakeClock:
    return FakeClock(datetime(2026, 12, 2, 10, 0, tzinfo=BANK_TZ))


@pytest.fixture
def audit_log():
    audit.clear()
    yield audit
    audit.clear()


@pytest.fixture
def accounts() -> AccountRepository:
    repo = AccountRepository()
    repo.add(Account("ACC-1", "CUST-1", balance_agorot=10_000_000))  # 100,000 ILS
    repo.add(Account("ACC-2", "CUST-2", balance_agorot=0))
    repo.add(Account("ACC-3", "CUST-1", balance_agorot=0))  # second account of CUST-1
    return repo


@pytest.fixture
def service(accounts, fake_clock, audit_log) -> TransferService:
    return TransferService(accounts, fake_clock)
