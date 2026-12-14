import hashlib
import math
import unittest
from maps_core.core import Coordinate,Place,Route,distance_m,rank_routes,search_places,verify_payload

class CoreTests(unittest.TestCase):
    def test_coordinate_bounds(self):
        for lat,lon in [(91,0),(0,-181),(math.nan,0),(True,0)]:
            with self.subTest(lat=lat,lon=lon), self.assertRaises(ValueError):
                Coordinate(lat,lon)
    def test_distance_identity(self):
        self.assertEqual(distance_m(Coordinate(0,0),Coordinate(0,0)),0)
    def test_distance_equator(self):
        self.assertAlmostEqual(distance_m(Coordinate(0,0),Coordinate(0,1)),111195.08,places=1)
    def test_antimeridian(self):
        self.assertAlmostEqual(distance_m(Coordinate(0,179.5),Coordinate(0,-179.5)),111195.08,places=1)
    def test_antipodes(self):
        self.assertAlmostEqual(distance_m(Coordinate(0,0),Coordinate(0,180)),math.pi*6371008.8,places=3)
    def test_ranking(self):
        routes=[Route("A",10,50),Route("B",20,20,0)]
        self.assertEqual(rank_routes(routes)[0]["id"],"A")
        self.assertEqual(rank_routes(routes,"shortest")[0]["id"],"B")
        self.assertEqual(rank_routes(routes,"lowest_known_toll")[0]["id"],"B")
        self.assertIsNone(rank_routes(routes)[0]["toll"])
    def test_invalid_routes(self):
        with self.assertRaises(ValueError): Route("X",-1,0)
        with self.assertRaises(ValueError): Route("X",math.inf,0)
        with self.assertRaises(ValueError): rank_routes([Route("X",1,2),Route("X",2,3)])
        with self.assertRaises(ValueError): rank_routes([],"unknown")
    def test_search(self):
        places=[Place("p","North Park",Coordinate(0,0)),Place("q","Park Library",Coordinate(0,1))]
        self.assertEqual([p.identifier for p in search_places(places," PARK ")],["q","p"])
        self.assertEqual(search_places(places,"missing"),[])
        self.assertEqual(len(search_places(places,"park",1)),1)
        with self.assertRaises(ValueError): search_places(places,"")
        with self.assertRaises(ValueError): search_places(places,"park",True)
    def test_integrity(self):
        payload=b"synthetic map data"
        digest=hashlib.sha256(payload).hexdigest()
        self.assertTrue(verify_payload(payload,digest,len(payload)))
        self.assertFalse(verify_payload(payload+b"x",digest,len(payload)))
        self.assertFalse(verify_payload(payload,"0"*64,len(payload)))
        self.assertFalse(verify_payload(payload,digest,len(payload),max_bytes=1))
        self.assertFalse(verify_payload(payload,"invalid",len(payload)))

if __name__=="__main__":
    unittest.main()
