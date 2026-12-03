import pytest
import mobile.podcastdl as mod

CASES = [
    ("pdl_guid_stable", (1,)),
    ("pdl_resume_offset", (1,)),
    ("pdl_playing_guard", (1,)),
    ("pdl_unsub_cleanup", (1,)),
    ("pdl_progress_merge", (1,)),
    ("pdl_source_check", (1,)),
    ("load_podcastdl", (1,)),
    ("build_podcastdl", (1,)),
    ("render_podcastdl", (1,)),
    ("validate_podcastdl", (1,)),
    ("metrics_podcastdl", (1,)),
    ("audit_podcastdl", (1,)),
    ("fallback_podcastdl", (1,)),
    ("determinism_podcastdl", (1,)),
    ("replay_podcastdl", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
