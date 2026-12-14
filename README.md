# GoreeCloud Maps

*Navigate your world. Own your location data.*

Independent local-first geographic intelligence, mapping and navigation. This initial original-source baseline contains an offline Python domain library and CLI for coordinate validation, great-circle measurement, ranking supplied route candidates, synthetic place search and bounded payload integrity checks. It does not include a map renderer, live route engine, geographic dataset, server, or operational integrations. No real navigation or release is claimed.

## Run locally

Requires Python 3.10+ (other runtimes not yet qualified). No package installation or network access needed.

```sh
python3 -m unittest discover -s tests -v
python3 -m maps_core distance 0 0 0 1
python3 -m maps_core demo-routes --preference lowest_known_toll
python3 -m maps_core demo-search park
```

Examples are synthetic. Distances are great-circle, not road distances. No location uploads or telemetry are implemented. Operators must independently provide their own infrastructure and explicitly configure authorized services after qualification.

- [Features](docs/FEATURES.md)
- [Objectives](docs/OBJECTIVES.md)
- [Roadmap](docs/ROADMAP.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Imports](docs/IMPORTS.md)
- [Security](docs/SECURITY.md)

Original source is Apache-2.0; imported components and geographic data retain their own rights and obligations.

A selective BSD-3-Clause PMTiles tile-index import and validated adapter are included. See [provenance](engines/pmtiles/PROVENANCE.md); no archive reader or writer is included.

Internal document revision: rev.2
Last edited: 2026-12-14T23:17:53+00:00
