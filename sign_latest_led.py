def canonical_stations_json(stations: dict) -> str:
    return json.dumps(stations, ensure_ascii=False, separators=(",", ":"), sort_keys=True)