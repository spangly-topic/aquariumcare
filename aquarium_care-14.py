# === Stage 14: Поиск дубликатов ===
# Project: AquariumCare
from datetime import date


def normalize_field(value):
    if isinstance(value, str):
        return value.strip().lower()
    return value


def normalize_date(value):
    if isinstance(value, date):
        return value.isoformat()
    return str(value).strip()


def normalize_aquarium(aquarium):
    return {
        "name": normalize_field(aquarium.get("name", "")),
        "volume": normalize_field(aquarium.get("volume", "")),
        "type": normalize_field(aquarium.get("type", "")),
        "last_change": normalize_date(aquarium.get("last_change", "")),
    }


def is_duplicate_candidate(a, b):
    return normalize_aquarium(a) == normalize_aquarium(b)


def find_duplicate_ponds(aquariums):
    seen = {}
    duplicates = []
    for aquarium in aquariums:
        key = normalize_aquarium(aquarium)
        if key in seen:
            duplicates.append((seen[key], aquarium))
        else:
            seen[key] = aquarium
    return duplicates


def group_duplicate_ponds(aquariums):
    groups = {}
    for aquarium in aquariums:
        key = normalize_aquarium(aquarium)
        groups.setdefault(key, []).append(aquarium)
    return [group for group in groups.values() if len(group) > 1]


def find_duplicate_indices(aquariums):
    seen = {}
    indices = []
    for index, aquarium in enumerate(aquariums):
        key = normalize_aquarium(aquarium)
        if key in seen:
            indices.append((seen[key], index))
        else:
            seen[key] = index
    return indices


def remove_duplicate_ponds(aquariums):
    unique_ponds = []
    seen = set()
    for aquarium in aquariums:
        key = normalize_aquarium(aquarium)
        if key not in seen:
            seen.add(key)
            unique_ponds.append(aquarium)
    return unique_ponds
