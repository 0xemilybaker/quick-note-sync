# Usage Notes
Daily Loom is driven by a small CLI. The available commands are:
- `draft`: capture a new note and flag it as ready to sync
- `queue`: inspect how many bundles are prepared for the mock sync
- `sync`: mark all ready bundles as synced (no real network)

Every run instantiates a fresh `LocalQueue` to keep the flow simplistic; the idea is to keep the code readable while leaving room for a persistence layer later.
