from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    telegram_id: int
    first_name: str
    last_name: Optional[str] = None
    username: Optional[str] = None

@dataclass
class TestResult:
    telegram_id: int
    test_topic: str
    score: int
    total: int
