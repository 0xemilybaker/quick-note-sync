from dataclasses import dataclass, asdict
from datetime import datetime
from uuid import uuid4


@dataclass
class DraftNote:
    id: str
    content: str
    created: str
    ready_to_sync: bool = False


    @classmethod
    def create(cls, content: str):
        return cls(id=str(uuid4()), content=content, created=datetime.utcnow().isoformat() + "Z")


    def to_json(self):
        payload = asdict(self)
        payload["created"] = self.created
        return payload


@dataclass
class SyncBundle:
    draft: DraftNote
    synced: bool = False

    def mark_synced(self):
        self.synced = True


def example_bundle():
    draft = DraftNote.create("Morning notes, capturing today's standup.")
    return SyncBundle(draft=draft)
