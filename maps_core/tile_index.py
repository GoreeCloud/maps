"""Validated interface to the isolated PMTiles tile-index primitives."""
from engines.pmtiles.tile_id import zxy_to_tileid, tileid_to_zxy

MAX_ZOOM = 31
MAX_TILE_ID = ((1 << (2 * (MAX_ZOOM + 1))) - 1) // 3 - 1

def tile_id(z: int, x: int, y: int) -> int:
    if any(type(n) is not int for n in (z, x, y)):
        raise ValueError("tile coordinates must be integers")
    if not 0 <= z <= MAX_ZOOM or not 0 <= x < (1 << z) or not 0 <= y < (1 << z):
        raise ValueError("tile coordinates outside supported range")
    return zxy_to_tileid(z, x, y)

def tile_coordinates(identifier: int) -> tuple[int, int, int]:
    if type(identifier) is not int or not 0 <= identifier <= MAX_TILE_ID:
        raise ValueError("tile identifier outside supported range")
    return tileid_to_zxy(identifier)
