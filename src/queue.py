from typing import List

from .models import DraftNote, SyncBundle


class LocalQueue:
    def __init__(self):
        self.bundles: List[SyncBundle] = []

    def capture(self, text: str) -> SyncBundle:
        note = DraftNote.create(text)
        bundle = SyncBundle(draft=note)
        self.bundles.append(bundle)
        return bundle

    def ready_bundles(self) -> List[SyncBundle]:
        return [bundle for bundle in self.bundles if not bundle.synced]

    def mark_ready(self, bundle: SyncBundle):
        bundle.draft.ready_to_sync = True

    def sync_all(self):
        for bundle in self.ready_bundles():
            bundle.mark_synced()
        return len(self.ready_bundles())
