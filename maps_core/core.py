"""Deterministic synthetic-data foundations; not a road-routing engine."""
from dataclasses import dataclass
from math import asin, cos, isfinite, radians, sin, sqrt
import hashlib
import hmac
import re
import unicodedata

def _number(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise ValueError(f"{name} must be finite numeric")
    return float(value)

@dataclass(frozen=True)
class Coordinate:
    latitude: float
    longitude: float
    def __post_init__(self):
        if not -90 <= _number(self.latitude, "latitude") <= 90:
            raise ValueError("latitude outside range")
        if not -180 <= _number(self.longitude, "longitude") <= 180:
            raise ValueError("longitude outside range")

def distance_m(a: Coordinate, b: Coordinate) -> float:
    """Great-circle distance, not a road distance."""
    p, q = radians(a.latitude), radians(b.latitude)
    dp, dl = q-p, radians(b.longitude-a.longitude)
    x = sin(dp/2)**2 + cos(p)*cos(q)*sin(dl/2)**2
    return 6371008.8 * 2 * asin(sqrt(max(0, min(1, x))))

@dataclass(frozen=True)
class Route:
    identifier: str
    seconds: float
    meters: float
    toll: float | None = None
    def __post_init__(self):
        if not isinstance(self.identifier,str) or not self.identifier.strip():
            raise ValueError("route ID required")
        for name in ("seconds","meters","toll"):
            value = getattr(self,name)
            if value is None and name == "toll":
                continue
            if not 0 <= _number(value,name) <= 1e12:
                raise ValueError(f"{name} outside supported range")

def rank_routes(routes, preference="fastest"):
    """Rank supplied candidates only; missing toll is never treated as zero."""
    routes = tuple(routes)
    if len({r.identifier for r in routes}) != len(routes):
        raise ValueError("duplicate route IDs")
    if preference == "fastest":
        key = lambda r: (r.seconds,r.meters,r.identifier)
    elif preference == "shortest":
        key = lambda r: (r.meters,r.seconds,r.identifier)
    elif preference == "lowest_known_toll":
        key = lambda r: (r.toll is None, r.toll if r.toll is not None else 0,r.seconds,r.identifier)
    else:
        raise ValueError("unsupported preference")
    return [{"id":r.identifier,"preference":preference,"seconds":r.seconds,
             "meters":r.meters,"toll":r.toll,"toll_known":r.toll is not None}
            for r in sorted(routes,key=key)]

@dataclass(frozen=True)
class Place:
    identifier: str
    name: str
    coordinate: Coordinate
    def __post_init__(self):
        if not isinstance(self.identifier,str) or not self.identifier.strip() or not isinstance(self.name,str) or not self.name.strip():
            raise ValueError("place ID and name required")

def _normalize(text):
    return unicodedata.normalize("NFKC",text).casefold().strip()

def search_places(places, query, limit=20):
    if not isinstance(query,str) or not 1 <= len(query.strip()) <= 256:
        raise ValueError("query length outside range")
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("limit outside range")
    q = _normalize(query)
    matches = [p for p in places if q in _normalize(p.name)]
    return sorted(matches,key=lambda p: (not _normalize(p.name).startswith(q),_normalize(p.name),p.identifier))[:limit]

def verify_payload(payload: bytes, expected_sha256: str, expected_size: int, max_bytes: int=16*1024*1024) -> bool:
    """Integrity only; the expected digest must come from an independently trusted source."""
    if not isinstance(payload,bytes) or type(expected_size) is not int or type(max_bytes) is not int:
        return False
    if not 0 <= expected_size <= max_bytes <= 16*1024*1024 or len(payload) != expected_size:
        return False
    if not isinstance(expected_sha256,str) or not re.fullmatch(r"[a-fA-F0-9]{64}",expected_sha256):
        return False
    return hmac.compare_digest(hashlib.sha256(payload).hexdigest(),expected_sha256.lower())
