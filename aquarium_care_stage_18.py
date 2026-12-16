# === Stage 18: Статусы записей ===
# Project: AquariumCare
from dataclasses import dataclass, field
from datetime import date
from enum import Enum


class AquariumStatus(Enum):
    """Статусы жизненного цикла аквариума."""

    EMPTY = "пустой"
    STARTING = "запуск"
    ESTABLISHED = "зрелый"
    MAINTENANCE = "на обслуживании"
    CLOSED = "закрыт"


_TRANSITIONS = {
    AquariumStatus.EMPTY: [AquariumStatus.STARTING, AquariumStatus.CLOSED],
    AquariumStatus.STARTING: [AquariumStatus.ESTABLISHED, AquariumStatus.MAINTENANCE, AquariumStatus.CLOSED],
    AquariumStatus.ESTABLISHED: [AquariumStatus.MAINTENANCE, AquariumStatus.CLOSED],
    AquariumStatus.MAINTENANCE: [AquariumStatus.ESTABLISHED, AquariumStatus.CLOSED],
    AquariumStatus.CLOSED: [],
}


@dataclass
class Aquarium:
    name: str
    volume_liters: float
    type: str
    last_change: date = field(default_factory=date.today)
    status: AquariumStatus = AquariumStatus.EMPTY

    def is_allowed_transition(self, target: AquariumStatus) -> bool:
        return target in _TRANSITIONS[self.status]

    def change_status(self, target: AquariumStatus) -> bool:
        if not self.is_allowed_transition(target):
            return False
        self.status = target
        return True

    def __post_init__(self):
        if self.status not in _TRANSITIONS:
            raise ValueError(f"Неизвестный статус аквариума: {self.status}")
