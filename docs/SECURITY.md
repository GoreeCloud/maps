# Security and privacy

Initial code has no network, storage, credentials, real geographic datasets, or service endpoints. It processes only caller-supplied coordinates, candidate routes, names, and bounded byte payloads in memory. SHA-256 matching alone cannot authenticate an untrusted manifest; signed metadata and independently trusted keys remain required before regional package distribution. Do not use current CLI output for driving or other safety-sensitive guidance.

Future protected services require verified identity, resource-specific authorization, denied-by-default access, scoped operator-owned credentials, input/size limits, safe data retention, explicit consent/revocation, no unsolicited telemetry, isolated engines, independent hosting and rollback. Reject untrusted/corrupt packages; verify recovery and dependency provenance. No live service is exposed. Report concerns through the repository's authorized maintenance process.

The PMTiles adapter rejects invalid and unbounded tile IDs/coordinates; untrusted archive parsing and generation remain excluded. Only pure indexing functions are imported.

Internal document revision: rev.2
Last edited: 2026-12-14T23:17:53+00:00
