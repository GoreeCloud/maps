import unittest
from maps_core.tile_index import tile_id, tile_coordinates, MAX_TILE_ID

class TileIndexTests(unittest.TestCase):
    def test_roundtrip(self):
        for point in [(0,0,0),(12,3423,1763),(31,(1<<31)-1,(1<<31)-1)]:
            self.assertEqual(tile_coordinates(tile_id(*point)),point)

    def test_bounds(self):
        for point in [(-1,0,0),(32,0,0),(1,-1,0),(1,0,2),(True,0,0),(1,0.5,0)]:
            with self.subTest(point=point), self.assertRaises(ValueError):
                tile_id(*point)
        for value in [-1,MAX_TILE_ID+1,True,1.2]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                tile_coordinates(value)
