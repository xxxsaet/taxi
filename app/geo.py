from math import asin, cos, radians, sin, sqrt


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Distance between two points on Earth in kilometres."""
    lat1, lon1, lat2, lon2 = map(radians, (lat1, lon1, lat2, lon2))
    a = sin((lat2 - lat1) / 2) ** 2 + cos(lat1) * cos(lat2) * sin((lon2 - lon1) / 2) ** 2
    return 2 * 6371.0 * asin(sqrt(a))


def estimate_fare(distance_km: float, base: int = 4000, per_km: int = 2500) -> int:
    """Fare in UZS: base fee + price per km, rounded to nearest 100."""
    return int(round((base + per_km * distance_km) / 100.0) * 100)
