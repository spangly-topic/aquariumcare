# === Stage 22: Общая сводка ===
# Project: AquariumCare
from collections import Counter


def summarize_tanks(tanks):
    """Формирует сводку по всем аквариумам: общее количество,
    распределение по объёму и самые свежие записи о подменах."""
    if not tanks:
        return {
            "total": 0,
            "by_volume": {},
            "latest": [],
        }

    by_volume = Counter()
    latest = []

    for tank in tanks:
        by_volume[tank.volume] += 1
        if tank.last_water_change:
            latest.append((tank.last_water_change, tank))

    latest.sort(key=lambda item: item[0], reverse=True)

    return {
        "total": len(tanks),
        "by_volume": dict(sorted(by_volume.items())),
        "latest": [record for _, record in latest],
    }


class Aquarium:
    """Модель аквариума с базовыми параметрами и историей подмен."""

    def __init__(self, name, volume, tank_type, last_water_change=None):
        self.name = name
        self.volume = volume
        self.type = tank_type
        self.last_water_change = last_water_change

    def __repr__(self):
        return (
            f"Aquarium(name={self.name!r}, volume={self.volume}, "
            f"type={self.type!r})"
        )


class WaterReading:
    """Модель замера параметров воды."""

    def __init__(self, tank, ph=None, nitrate=None, temperature=None, timestamp=None):
        self.tank = tank
        self.ph = ph
        self.nitrate = nitrate
        self.temperature = temperature
        self.timestamp = timestamp

    def __repr__(self):
        return (
            f"WaterReading(tank={self.tank.name!r}, ph={self.ph}, "
            f"nitrate={self.nitrate}, temperature={self.temperature}, "
            f"timestamp={self.timestamp!r})"
        )


if __name__ == "__main__":
    tanks = [
        Aquarium("Живой уголок", 20, "живой уголок", "2024-05-01"),
        Aquarium("Средний", 54, "свежеводный", "2024-06-15"),
        Aquarium("Большой", 120, "свежеводный", "2024-06-10"),
        Aquarium("Малёк", 10, "живой уголок", "2024-05-20"),
    ]

    summary = summarize_tanks(tanks)
    print("Всего аквариумов:", summary["total"])
    print("Распределение по объёму:", summary["by_volume"])
    print("Самые свежие подмены:")
    for record in summary["latest"]:
        print(" ", record.name, record.last_water_change)
