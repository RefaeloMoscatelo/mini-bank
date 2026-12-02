from dataclasses import dataclass
from datetime import datetime

from bank import audit
from bank.accounts import AccountRepository
from bank.clock import Clock
from bank.errors import ErrorCode, TransferError


@dataclass(frozen=True)
class Transfer:
    from_account_id: str
    to_account_id: str
    amount_agorot: int
    at: datetime


class TransferService:
    def __init__(self, accounts: AccountRepository, clock: Clock) -> None:
        self._accounts = accounts
        self._clock = clock
        self._history: list[Transfer] = []

    def transfer(self, from_account_id: str, to_account_id: str, amount_agorot: int) -> Transfer:
        now = self._clock.now()
        try:
            self._validate(from_account_id, to_account_id, amount_agorot)
        except TransferError as err:
            audit.log_event(now, "TRANSFER", from_account_id, amount_agorot, err.code.value,
                            to_account_id=to_account_id)
            raise

        source = self._accounts.get(from_account_id)
        target = self._accounts.get(to_account_id)
        source.balance_agorot -= amount_agorot
        target.balance_agorot += amount_agorot

        transfer = Transfer(from_account_id, to_account_id, amount_agorot, now)
        self._history.append(transfer)
        audit.log_event(now, "TRANSFER", from_account_id, amount_agorot, "SUCCESS",
                        to_account_id=to_account_id)
        return transfer

    def history(self, account_id: str) -> list[Transfer]:
        return [t for t in self._history if t.from_account_id == account_id]

    def _validate(self, from_account_id: str, to_account_id: str, amount_agorot: int) -> None:
        if amount_agorot <= 0:
            raise TransferError(ErrorCode.INVALID_AMOUNT)
        if from_account_id == to_account_id:
            raise TransferError(ErrorCode.SAME_ACCOUNT)
        source = self._accounts.get(from_account_id)
        self._accounts.get(to_account_id)
        if source.balance_agorot < amount_agorot:
            raise TransferError(ErrorCode.INSUFFICIENT_FUNDS)
