# Import candidates and admission

No upstream source or geographic datasets have been imported.

| Candidate | Intended responsibility | Preliminary license metadata |
|---|---|---|
| [Valhalla](https://github.com/valhalla/valhalla) | Navigation | MIT according to upstream README; verify exact notices |
| [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) | Web rendering | BSD-3-Clause according to upstream README |
| [MapLibre Native](https://github.com/maplibre/maplibre-native) | Native rendering | BSD-2-Clause metadata |
| [Planetiler](https://github.com/onthegomap/planetiler) | Tile generation | Apache-2.0 metadata |
| [Martin](https://github.com/maplibre/martin) | Tile delivery | Apache-2.0 metadata; exact terms to inspect |
| [Photon](https://github.com/komoot/photon) | Search | Apache-2.0 metadata |
| [PMTiles](https://github.com/protomaps/PMTiles) | Portable storage | Per implementation; unresolved exact terms |
| [PostGIS](https://postgis.net/) | Spatial DB | Verify version and distribution obligations |
| [OpenStreetMap](https://www.openstreetmap.org/copyright) | Geographic data | ODbL; attribution and applicable share-alike requirements |

Audit exact stable versions/commits, component files, licensing/notice obligations, transitive dependencies, security, build requirements, retained tests and resource costs before admitting any source. Evaluate Nominatim, Overture, Organic Maps, GraphHopper, Osmium, OpenTripPlanner, GDAL, OpenTopoData, CesiumJS and Mapillary/KartaView only where necessary; avoid redundant engines. Public OSM tile services are not offline/bulk distribution sources. Imagery/traffic/transit data rights and coverage require independent qualification.

Internal document revision: rev.1
Last edited: 2026-12-14T23:15:26+00:00
