#!/usr/bin/env python3
"""Find active USGS stream gauges nearest a fishing spot.

Usage: python3 tools/nearest_gauge.py LAT LON [radius_miles]
Prints gauges reporting discharge, nearest first, with the latest flow,
so the right one can be added to gauges.json.
"""
import json
import math
import sys
import urllib.request


def miles(lat1, lon1, lat2, lon2):
    r = 3958.8
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def main():
    lat, lon = float(sys.argv[1]), float(sys.argv[2])
    radius = float(sys.argv[3]) if len(sys.argv) > 3 else 15
    dlat = radius / 69.0
    dlon = radius / (69.0 * math.cos(math.radians(lat)))
    bbox = f"{lon - dlon:.4f},{lat - dlat:.4f},{lon + dlon:.4f},{lat + dlat:.4f}"
    url = ("https://waterservices.usgs.gov/nwis/iv/?format=json&siteStatus=active"
           f"&parameterCd=00060&period=PT6H&bBox={bbox}")
    with urllib.request.urlopen(url, timeout=60) as r:
        data = json.load(r)
    rows = []
    for ts in data["value"]["timeSeries"]:
        info = ts["sourceInfo"]
        loc = info["geoLocation"]["geogLocation"]
        vals = ts["values"][0]["value"]
        latest = vals[-1]["value"] if vals else "-"
        d = miles(lat, lon, loc["latitude"], loc["longitude"])
        rows.append((d, info["siteCode"][0]["value"], info["siteName"], latest))
    if not rows:
        print("No active gauges within", radius, "miles. Try a bigger radius.")
        return
    for d, sid, name, latest in sorted(rows)[:10]:
        print(f"{d:5.1f} mi  {sid:<15} {latest:>8} cfs  {name}")


if __name__ == "__main__":
    main()
