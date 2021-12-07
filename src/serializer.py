import json
from typing import Iterable

from .queue import LocalQueue


def bundle_dump(bundles: Iterable) -> str:
    return json.dumps([
        {
            "id": bundle.draft.id,
            "content": bundle.draft.content,
            "ready": bundle.draft.ready_to_sync,
            "synced": bundle.synced,
        }
        for bundle in bundles
    ])


def preview_snapshot():
    queue = LocalQueue()
    bundle = queue.capture("Just a preview note")
    bundle.draft.ready_to_sync = True
    return bundle_dump(queue.ready_bundles())
