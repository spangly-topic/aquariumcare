# === Stage 15: Слияние записей ===
# Project: AquariumCare
from __future__ import annotations


def _coerce(value, cast):
    return cast(value) if value is not None else None


def _pick(field, records):
    if not records:
        return None
    best = records[0]
    for candidate in records[1:]:
        a = _coerce(candidate.get(field), _pick_value)
        b = _coerce(best.get(field), _pick_value)
        if a is None:
            continue
        if b is None:
            best = candidate
            continue
        if a > b:
            best = candidate
    return best


def _pick_value(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        return value
    return value


AquariumRecord = dict


def merge_aquariums(records):
    if not records:
        raise ValueError("Требуется не менее одной записи аквариума")

    chosen = {}
    for field in ("название", "объём", "тип"):
        winner = _pick(field, records)
        chosen[field] = winner.get(field) if winner else None

    last = None
    for record in records:
        last = record
    chosen["дата подмены"] = last.get("дата подмены") if last else None

    return chosen
