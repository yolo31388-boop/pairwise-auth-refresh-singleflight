import pytest
import desktop.authrefresh as mod

CASES = [
    ("arf_singleflight", (1,)),
    ("arf_queue_replay", (1,)),
    ("arf_logout_priority", (1,)),
    ("arf_account_binding", (1,)),
    ("arf_backoff_retry", (1,)),
    ("arf_unified_logout", (1,)),
    ("load_authrefresh", (1,)),
    ("build_authrefresh", (1,)),
    ("render_authrefresh", (1,)),
    ("validate_authrefresh", (1,)),
    ("metrics_authrefresh", (1,)),
    ("audit_authrefresh", (1,)),
    ("fallback_authrefresh", (1,)),
    ("determinism_authrefresh", (1,)),
    ("replay_authrefresh", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
