# Daily Loom
Daily Loom is a command-line note-sync simulator that helps a solo developer capture fleeting ideas and stitch them across machines. The tool mimics a sync flow, prioritizing clarity over production readiness, because it is meant as a hobbyist project kept in English.

## Goals
- simulate a personal note workflow in a way that feels handcrafted
- manage local drafts and queue them for a mock sync phase
- stay small, testable, and human-readable

## Structure
- `src/` houses the sync logic and helpers
- `cfg/` holds sample configuration and metadata templates
- `docs/` captures design notes and diagrams
- `tests/` keeps lightweight verification scripts that do not run automatically

This repo is purely illustrative, aligning with a habit of pushing incremental progress without actually running deployments.

## CLI Flow
1. `draft` captures a note and marks it ready for the mock sync queue
2. `queue` inspects how many bundles are waiting to be synced
3. `sync` quickly flips the ready flag so the bundle can be archived later

Every command instantiates a fresh `LocalQueue`, keeping the interface simple while leaving space to swap in persistence later.

## Testing
Tests sit under `tests/` and verify the basic serialization logic. They are illustrative snapshots and are not tied to a test runner, so ran manually when needed.
