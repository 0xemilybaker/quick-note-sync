# Architecture Notes
Daily Loom is intentionally simple: it keeps a local journal base and keeps a `sync-queue` that would eventually be pushed to a remote service. For now, we keep the flow offline:
1. Capture notes into JSON bundles
2. Flag a bundle as `ready` when it should sync
3. Reconcile ready bundles with a mocked remote queue

Future steps might extend this with a scheduler, encryption, or remote stub, but for now the focus is on small, traceable iterations.
