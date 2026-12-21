# === Stage 19: Смена статуса ===
# Project: AquariumCare
from datetime import date


class AquariumStatus:
    STARTED = "started"
    MAINTAINED = "maintained"
    CLOSED = "closed"
    REOPENED = "reopened"

    ALL = (STARTED, MAINTAINED, CLOSED, REOPENED)


class Aquarium:
    def __init__(self, name, volume, tank_type):
        self.name = name
        self.volume = volume
        self.tank_type = tank_type
        self.status = AquariumStatus.STARTED
        self.last_change_date = None
        self.change_reasons = []

    @property
    def is_active(self):
        return self.status in (AquariumStatus.STARTED, AquariumStatus.REOPENED)

    def change_status(self, new_status, reason, on_date=None):
        if new_status not in AquariumStatus.ALL:
            raise ValueError(
                f"Недопустимый статус: {new_status!r}. "
                f"Допустимые: {', '.join(AquariumStatus.ALL)}"
            )
        if not reason or not reason.strip():
            raise ValueError("Причина смены статуса обязательна")
        if not self.is_active and new_status == AquariumStatus.STARTED:
            raise ValueError(
                f"Аквариум '{self.name}' закрыт; повторный запуск не разрешён"
            )
        if self.is_active and new_status == AquariumStatus.REOPENED:
            raise ValueError(
                f"Аквариум '{self.name}' уже активен; повторный запуск не разрешён"
            )
        if on_date is None:
            on_date = date.today()
        self.status = new_status
        self.last_change_date = on_date
        self.change_reasons.append((on_date, reason))
        return self.status
