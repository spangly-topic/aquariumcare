# === Stage 21: Просмотр истории ===
# Project: AquariumCare
from datetime import date


class AquariumRecord:
    def __init__(self, name, volume, aquarium_type, last_change, fish):
        self.name = name
        self.volume = volume
        self.aquarium_type = aquarium_type
        self.last_change = last_change
        self.fish = fish

    def __str__(self):
        fish_str = ""
        if self.fish:
            fish_str = ", ".join([fish for fish in self.fish]) + "."
        else:
            fish_str = "Рыбы не указаны."
        return (
            f"Аквариум: {self.name}\n"
            f"Объём: {self.volume} л\n"
            f"Тип: {self.aquarium_type}\n"
            f"Последняя подмена: {self.last_change}\n"
            f"Обитатели: {fish_str}"
        )


if __name__ == "__main__":
    aquarium = AquariumRecord(
        name="Рыбный сад",
        volume=100,
        aquarium_type="Свек",
        last_change=date(2024, 1, 15),
        fish=["Золотая рыбка", "Гуппи", "Неон"],
    )
    print(aquarium)
