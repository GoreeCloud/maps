# Architecture

Maps owns cartography, navigation, discovery and journeys; Locations owns personal telemetry and history. Original clients use the future unified Maps API and domain service. Valhalla handles routing; MapLibre renders maps; Planetiler generates tiles; Martin serves maps; Photon indexes search; PMTiles supplies portable storage; PostGIS provides spatial queries. OSM data is independently sourced. These are candidate boundaries, not live components.

Keep source and responsibilities modular with adapters, explicit data ownership, bounded requests, fault isolation and consistent errors. UI is original, map-first, accessible and native-first; no upstream application frontend. Use verified GoreeCloud UI, Mesh, Identity, Open Sync, Wardveil and GoreeShield contracts. No competing identity or sync backend. No private infrastructure configuration. Current pure domain code intentionally has no network or persistence.

The isolated PMTiles tile-ID primitives sit behind the original maps_core.tile_index adapter; no network or archive I/O.

Internal document revision: rev.2
Last edited: 2026-12-14T23:17:53+00:00
