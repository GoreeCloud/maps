"""Offline CLI; no service, location permission, or telemetry."""
import argparse
import json
from .core import Coordinate, Place, Route, distance_m, rank_routes, search_places

def main():
    parser = argparse.ArgumentParser(description="GoreeCloud Maps original offline domain demonstration")
    sub = parser.add_subparsers(dest="command",required=True)
    d = sub.add_parser("distance",help="great-circle distance, not driving distance")
    for n in ("lat1","lon1","lat2","lon2"):
        d.add_argument(n,type=float)
    r = sub.add_parser("demo-routes",help="rank synthetic route candidates")
    r.add_argument("--preference",choices=["fastest","shortest","lowest_known_toll"],default="fastest")
    s = sub.add_parser("demo-search",help="search synthetic places")
    s.add_argument("query")
    args = parser.parse_args()
    try:
        if args.command=="distance":
            result={"great_circle_m":distance_m(Coordinate(args.lat1,args.lon1),Coordinate(args.lat2,args.lon2))}
        elif args.command=="demo-routes":
            result={"synthetic":True,"routes":rank_routes([Route("A",600,8000,None),Route("B",720,6000,0)],args.preference)}
        else:
            places=[Place("p1","Example Library",Coordinate(0,0)),Place("p2","Example Park",Coordinate(0,1))]
            result={"synthetic":True,"places":[{"id":p.identifier,"name":p.name} for p in search_places(places,args.query)]}
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result,ensure_ascii=False,allow_nan=False))

if __name__=="__main__":
    main()
