# PMTiles selective import

Revision: rev.1
Last edited: 2026-12-14T23:17:53+00:00

Upstream: https://github.com/protomaps/PMTiles
Commit: 2a924423ca7db9a17157e5b17cb50437ac2c5f62 (immutable candidate; not a verified release tag)
Original files and Git blobs:
- LICENSE: ec3d69a55220793cb4b2074ebe202df25f9cb417
- python/pmtiles/pmtiles/tile.py: 1a71e0c8ef8fedcb14cd1656e9d7a0e0e77a91a3
- python/pmtiles/test/test_tile.py: 468a81e2d474fcf843334972ecca3fdc9c8fb323

The BSD-3-Clause reference implementation license is retained in full. Imported exactly three pure functions: rotate, zxy_to_tileid, tileid_to_zxy; retained TestTileId with import path adapted. The functions have no runtime dependencies beyond Python built-ins. No parser, reader, writer, converter, CLI, demo data, or upstream frontend is admitted. Those require separate qualification, including bounded decompression/traversal, archive offsets, and deduplication correctness. Use the original validated adapter rather than accepting unbounded coordinates. No map archive processing, downloading or rendering is implemented by this import.
