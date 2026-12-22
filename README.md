# Flood and erosion in Kinshasa

Open Cities Africa · DR Congo · Urban resilience

In Kinshasa, gullies can interrupt a route to a school while river flooding threatens homes a few streets away.

As part of Open Cities Africa, I worked with satellite imagery, field surveys, institutional layers and OpenStreetMap digitizing campaigns. We mapped buildings, roads, drainage channels, schools, health facilities and erosion zones. Reading the neighborhood maps together shows where multiple hazards affect the same infrastructure and where on-site verification is most useful.

[![Erosion zones, roads and vulnerable services](https://csinga.github.io/previews/open-cities-1.jpg)](https://csinga.github.io/media/open-cities-1.jpg)

[Portfolio study](https://csinga.github.io/projects/open-cities/) · [Plate 1](https://csinga.github.io/media/open-cities-1.jpg) · [Plate 2](https://csinga.github.io/media/open-cities-2.jpg) · [Plate 3](https://csinga.github.io/media/open-cities-3.png) · [Plate 4](https://csinga.github.io/media/kinshasa-nine.jpg) · [Plate 5](https://csinga.github.io/media/kinshasa-twelve.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

The school and road encounter both hazards. Only the school touches a cell with both hazards at once.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python exposure.py
python exposure.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](exposure.py) · [Tests](test_exposure.py)

## How it works

Rasterize the two hazard layers on one grid. Each asset has a type and a list of intersected zero-based row and column pairs. An asset may touch both hazards in separate cells, so report the number of cells with direct overlap as well as the unique affected asset count.

## Interpretation and limits

A cell intersection is a screening indicator. It does not measure loss or structural damage. Cross-check with field observations, seasonal water levels and local access routes.

Author · Cedric Singa
