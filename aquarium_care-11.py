# === Stage 11: Группировка ===
# Project: AquariumCare
from collections import defaultdict


class AquariumVolumeGroup:
    def __init__(self, volume, name):
        self.volume = volume
        self.name = name
        self.count = 0

    def add(self):
        self.count += 1

    def __repr__(self):
        return f"Аква-группа(объём={self.volume}, название={self.name}, кол-во={self.count})"


def group_by_volume(aquariums):
    groups = defaultdict(AquariumVolumeGroup)
    for aquarium in aquariums:
        volume = aquarium.get("volume")
        name = aquarium.get("name")
        if volume not in groups:
            groups[volume] = AquariumVolumeGroup(volume, name)
        groups[volume].add()
    return dict(sorted(groups.items(), key=lambda item: item[0]))


def display_volume_groups(groups):
    print("Группировка аквариумов по объёму:")
    for volume, group in groups.items():
        print(f"  Объём {volume}: {group.count} шт.")


if __name__ == "__main__":
    sample = [
        {"name": "Рыбки", "volume": 50},
        {"name": "Тропики", "volume": 100},
        {"name": "Золотые", "volume": 50},
        {"name": "Суккуленты", "volume": 200},
    ]
    grouped = group_by_volume(sample)
    display_volume_groups(grouped)
