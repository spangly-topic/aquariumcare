# === Stage 17: Избранное ===
# Project: AquariumCare
from datetime import date


class Aquarium:
    def __init__(self, name, volume, aquatype, last_change):
        self.name = name
        self.volume = volume
        self.aquatype = aquatype
        self.last_change = last_change
        self.is_favorite = False

    def add_favorite(self):
        self.is_favorite = True

    def remove_favorite(self):
        self.is_favorite = False

    def is_favorite_flag(self):
        return self.is_favorite


def collect_favorites(aquarium_list):
    favorites = []
    for aquarium in aquarium_list:
        if aquarium.is_favorite_flag():
            favorites.append(aquarium)
    return favorites


if __name__ == "__main__":
    tanks = [
        Aquarium("Рыбный", 50, "freshwater", date(2024, 1, 10)),
        Aquarium("Тропический", 120, "tropical", date(2024, 2, 5)),
        Aquarium("Суккулентный", 30, "plant", date(2024, 3, 1)),
    ]

    tanks[0].add_favorite()
    tanks[1].add_favorite()

    favorites = collect_favorites(tanks)
    for aquarium in favorites:
        print(aquarium.name, aquarium.volume, aquarium.is_favorite_flag())
