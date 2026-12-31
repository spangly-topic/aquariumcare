# === Stage 23: Недельный отчёт ===
# Project: AquariumCare
def render_water_reading(reading):
    lines = []
    lines.append("Замер воды:")
    lines.append(f"  Дата:     {reading['date']}")
    lines.append(f"  Температура: {reading['temperature']} C")
    lines.append(f"  pH:          {reading['ph']}")
    lines.append(f"  NH4:         {reading['nh4']}")
    lines.append(f"  NO2:         {reading['no2']}")
    lines.append(f"  NO3:         {reading['no3']}")
    return "\n".join(lines)


def render_tank_report(tank, readings):
    header = [
        "Недельный отчёт по аквариуму",
        f"Название: {tank['name']}",
        f"Объём:    {tank['volume']} л",
        f"Тип:      {tank['type']}",
        f"Последняя подмена: {tank['last_change_date']}",
    ]
    lines = ["=" * 40]
    lines.append("\n".join(header))
    lines.append("=" * 40)
    lines.append("")
    lines.append(f"{'Дата':<12}{'Temp':>8}{'pH':>6}{'NH4':>8}{'NO2':>8}{'NO3':>8}")
    lines.append("-" * 40)
    for r in readings:
        lines.append(
            f"{r['date']:<12}{r['temperature']:>8.1f}{r['ph']:>6.1f}"
            f"{r['nh4']:>8.2f}{r['no2']:>8.2f}{r['no3']:>8.2f}"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    tank = {
        "name": "Коралловый залив",
        "volume": 200,
        "type": "солевой",
        "last_change_date": "2025-01-05",
    }
    readings = [
        {"date": "2025-01-01", "temperature": 25.5, "ph": 8.2, "nh4": 0.02, "no2": 0.1, "no3": 20.0},
        {"date": "2025-01-08", "temperature": 26.0, "ph": 8.1, "nh4": 0.01, "no2": 0.2, "no3": 25.0},
    ]
    print(render_water_reading(readings[0]))
    print()
    print(render_tank_report(tank, readings))
