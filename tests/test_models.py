from src.models import DraftNote, SyncBundle


def test_draft_creation():
    note = DraftNote.create("Test stretch")
    assert note.content == "Test stretch"
    assert note.ready_to_sync is False


def test_sync_bundle_marks_synced():
    bundle = SyncBundle(draft=note := DraftNote.create("sync me"))
    assert not bundle.synced
    bundle.mark_synced()
    assert bundle.synced
    assert note.ready_to_sync is False
