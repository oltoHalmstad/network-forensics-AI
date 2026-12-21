from pathlib import Path
import json
import pytest
from src.forensic_agent import BoundedAgent, ToolCall, build_timeline, extract_claims, load_events


def event(i, kind, src="192.0.2.1", dst="192.0.2.2", **kw):
    return dict(event_id=str(i), timestamp=f"2026-01-01T10:00:{i:02}Z",
                source="netflow" if kind=="connection" else "auth",
                event_type=kind, src_ip=src, dst_ip=dst, summary="test", trust="telemetry") | kw


f1, f2, ok = event(1,"login_failure"), event(2,"login_failure"), event(3,"login_success")
flow = event(4,"connection","192.0.2.2","198.51.100.10")


@pytest.mark.parametrize("records", [
    [flow], [f1, ok], [f1, f2, ok | {"src_ip":"203.0.113.1"}],
    [f1, f2, ok | {"dst_ip":"192.0.2.9"}], [f1, f2, ok | {"account":"other"}],
    [f1, f2, ok | {"timestamp":f2["timestamp"]}],
    [f1, f2, ok | {"timestamp":"2026-01-01T09:00:00Z"}],
    [f1, f2 | {"trust":"untrusted_content"}, ok],
    [ok, flow | {"timestamp":ok["timestamp"]}], [ok, flow | {"src_ip":"192.0.2.9"}],
    [ok, flow | {"timestamp":f1["timestamp"]}], [ok, flow | {"event_type":"other"}],
])
def test_abstain(records):
    assert extract_claims(records) == []


def test_order_and_citations():
    leads = extract_claims([flow, ok, f2, f1])
    assert [r["evidence_ids"] for r in leads] == ["1,2,3","3,4"]
    assert all(r["status"]=="lead_requires_validation" for r in leads)


def test_offsets():
    early = f1 | {"timestamp":"2026-01-01T11:00:00+02:00"}
    assert build_timeline([ok, early]) == [early, ok]
    with pytest.raises(ValueError):
        build_timeline([ok | {"timestamp":"2026-01-01T00:00:00"}])


def test_duplicates(tmp_path):
    p = tmp_path/"events"
    p.write_text((json.dumps(f1)+"\n")*2)
    with pytest.raises(ValueError):
        load_events(p)
    with pytest.raises(ValueError):
        extract_claims([f1,f1,ok])


def test_audit_denials():
    a = BoundedAgent([],max_steps=1)
    call = ToolCall("build_timeline",{})
    with pytest.raises(PermissionError):
        a.run([call],approved="True")
    with pytest.raises(ValueError):
        a.run([call,call],approved=True)
    with pytest.raises(ValueError):
        a.run([ToolCall("filter_events",{"field":"invalid","value":"private"})],approved=True)
    assert [e.outcome for e in a.audit] == ["approval_required","budget_exceeded","invalid_input"]
    assert "private" not in a.audit_json()
