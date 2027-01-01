# Last Look

A final check of the water before a fishing trip: a simple live dashboard of USGS stream gauges for the rivers I fish. Open the GitHub Pages link; it pulls fresh readings from USGS every time it loads.

## Adding a gauge

Every gauge lives in `gauges.json`. To add one, copy a line inside a group's `sites` list and change it:

```json
{ "id": "01374941", "name": "Amawalk Outlet (Muscoot River)", "site": "Below Amawalk dam", "note": "Optional short tip." }
```

- `id`: the USGS site number (the digits in the gauge's USGS page address)
- `name` and `site`: how the card is labeled
- `note`: optional
- `cam`: optional link to a live webcam at that spot; shows a "Live cam" link on the card

To find the gauge nearest a fishing spot:

```
python3 tools/nearest_gauge.py LAT LON [radius_miles]
```

## Reading the cards

Status compares the latest flow to the USGS median for today's date: Low under 0.5×, Normal up to 1.5×, High to 3×, Very high to 6×, Blown out above that. The chart shows the last 7 days of flow (dashed line = today's median) and, if you tick the box, gauge height in feet. Gauge height is the water level at the gauge, not depth.

## Publishing changes to the page

When `index.html` changes, bump `APP_VERSION` in it and `appVersion` in `gauges.json` to the same new number. Open copies of the page see the newer number and reload themselves, so nobody is stuck on a cached version.
