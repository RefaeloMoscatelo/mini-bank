from dataclasses import dataclass

from bank.errors import ErrorCode, TransferError


@dataclass
class Account:
    account_id: str
    owner_id: str
    balance_agorot: int


class AccountRepository:
    def __init__(self) -> None:
        self._accounts: dict[str, Account] = {}

    def add(self, account: Account) -> None:
        self._accounts[account.account_id] = account

    def get(self, account_id: str) -> Account:
        try:
            return self._accounts[account_id]
        except KeyError:
            raise TransferError(ErrorCode.ACCOUNT_NOT_FOUND, account_id) from None
