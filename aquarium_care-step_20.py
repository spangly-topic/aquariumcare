# === Stage 20: История изменений ===
# Project: AquariumCare
from datetime import datetime


class AquariumChange:
    def __init__(self, change_type, description, date):
        self.change_type = change_type
        self.description = description
        self.date = date

    def __str__(self):
        return f"[{self.date}] {self.change_type}: {self.description}"


class Aquarium:
    def __init__(self, name, volume, tank_type):
        self.name = name
        self.volume = volume
        self.tank_type = tank_type
        self.last_water_change = None
        self.changes = []

    def add_change(self, change_type, description, date=None):
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.changes.append(AquariumChange(change_type, description, date))

    def get_changes(self, limit=5):
        return self.changes[-limit:]

    def __str__(self):
        history = "\n".join(str(c) for c in self.get_changes())
        return (
            f"Аквариум: {self.name} (объём: {self.volume} л, тип: {self.tank_type})\n"
            f"Последняя подмена воды: {self.last_water_change}\n"
            f"История изменений:\n{history}"
        )


if __name__ == "__main__":
    tank = Aquarium("Мой аквариум", 100, "Стекло")
    tank.add_change("Настройка", "Собран и заполнен", "2024-01-10 09:00:00")
    tank.add_change("Подмена воды", "30% объёма", "2024-01-20 14:30:00")
    tank.add_change("Подмена воды", "20% объёма", "2024-02-05 10:15:00")
    print(tank)
