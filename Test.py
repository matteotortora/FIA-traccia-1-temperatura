""" from analysis import group_temperatures

records = [
    {"station": "S01", "temperature": 20.0},
    {"station": "S02", "temperature": 20.0},
    {"station": "S01", "temperature": 22.0},
    {"station": "S02", "temperature": 19.0},
    {"station": "S01", "temperature": 18.0},
]

print(group_temperatures(records)) """



"""from analysis import compute_station_stats

records = [
    {"station": "S01", "temperature": 20.0}, {"station": "S02", "temperature": 20.0},
    {"station": "S03", "temperature": 18.0}, {"station": "S01", "temperature": 22.0},
    {"station": "S02", "temperature": 19.0}, {"station": "S03", "temperature": 21.0},
    {"station": "S01", "temperature": 18.0}, {"station": "S02", "temperature": 23.0},
    {"station": "S03", "temperature": 22.0}, {"station": "S01", "temperature": 21.0},
    {"station": "S02", "temperature": 21.0}, {"station": "S03", "temperature": 20.0},
    {"station": "S01", "temperature": 19.0}, {"station": "S02", "temperature": 17.0},
    {"station": "S03", "temperature": 23.0},
]

stats = compute_station_stats(records)
for station, s in stats.items():
    print(station, s) """
