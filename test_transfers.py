import pytest

from bank.errors import ErrorCode, TransferError


def test_moves_money_when_balance_is_sufficient(service, accounts):
    service.transfer("ACC-1", "ACC-2", 50_000)
    assert accounts.get("ACC-1").balance_agorot == 9_950_000
    assert accounts.get("ACC-2").balance_agorot == 50_000


def test_rejects_when_amount_is_not_positive(service):
    with pytest.raises(TransferError) as err:
        service.transfer("ACC-1", "ACC-2", 0)
    assert err.value.code == ErrorCode.INVALID_AMOUNT


def test_rejects_when_funds_are_insufficient(service):
    with pytest.raises(TransferError) as err:
        service.transfer("ACC-2", "ACC-1", 1)
    assert err.value.code == ErrorCode.INSUFFICIENT_FUNDS


def test_rejects_when_source_and_target_are_the_same(service):
    with pytest.raises(TransferError) as err:
        service.transfer("ACC-1", "ACC-1", 100)
    assert err.value.code == ErrorCode.SAME_ACCOUNT


def test_writes_audit_event_when_transfer_succeeds(service, audit_log):
    service.transfer("ACC-1", "ACC-2", 100)
    assert [e.outcome for e in audit_log.events()] == ["SUCCESS"]


def test_writes_audit_event_when_transfer_is_rejected(service, audit_log):
    with pytest.raises(TransferError):
        service.transfer("ACC-2", "ACC-1", 1)
    assert [e.outcome for e in audit_log.events()] == ["INSUFFICIENT_FUNDS"]
