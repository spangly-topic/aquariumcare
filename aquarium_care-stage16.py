# === Stage 16: Массовое обновление ===
# Project: AquariumCare
def find_aquariums(aquariums, condition):
    result = []
    for aquarium in aquariums:
        if condition(aquarium):
            result.append(aquarium)
    return result


def preview_changes(aquariums, condition, changes):
    print("Предварительный просмотр изменений:")
    matched = find_aquariums(aquariums, condition)
    if not matched:
        print("  Ничего не изменится.")
        return
    print(f"  Задето {len(matched)} аквариум(ов):")
    for aquarium in matched:
        print(f"    - {aquarium.name} ({aquarium.volume} л):")
        for parameter, value in changes.items():
            print(f"        {parameter}: -> {value}")


def update_aquariums(aquariums, condition, changes):
    updated = []
    for aquarium in aquariums:
        if condition(aquarium):
            for parameter, value in changes.items():
                setattr(aquarium, parameter, value)
            updated.append(aquarium)
    return updated


class Aquarium:
    def __init__(self, name, volume, type, last_change):
        self.name = name
        self.volume = volume
        self.type = type
        self.last_change = last_change


def main():
    aquariums = [
        Aquarium("Озерный", 200, "свежеводный", "2024-01-15"),
        Aquarium("Горный", 80, "пресноводный", "2024-02-01"),
        Aquarium("Тропический", 55, "пресноводный", "2024-01-20"),
        Aquarium("Солёный", 120, "морской", "2024-03-10"),
    ]


if __name__ == "__main__":
    main()
