from datetime import datetime
from typing import Protocol
from zoneinfo import ZoneInfo

BANK_TZ = ZoneInfo("Asia/Jerusalem")


class Clock(Protocol):
    def now(self) -> datetime: ...


class SystemClock:
    def now(self) -> datetime:
        return datetime.now(tz=BANK_TZ)
