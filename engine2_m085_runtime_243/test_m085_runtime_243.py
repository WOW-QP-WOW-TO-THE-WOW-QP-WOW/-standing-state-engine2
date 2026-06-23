from engine2_common_243 import RuntimeSignal
from lawful_relationship_gate_243 import lawful_relationship_gate_243
from relationship_exhaustion_guardian_243 import relationship_exhaustion_guardian_243
from fragmentation_risk_gate_243 import fragmentation_risk_gate_243
from resource_availability_gate_243 import resource_availability_gate_243
from resource_continuity_gate_243 import resource_continuity_gate_243
from reorganization_i_star_verification_243 import reorganization_i_star_verification_243
from syntheos_relationship_operator_probe_243 import syntheos_relationship_operator_probe_243
from m085_lifecycle_runtime_243 import run_m085_lifecycle_runtime_243


def test_functioning_relationship_produces_development():
    s = RuntimeSignal()
    r = lawful_relationship_gate_243(s)
    assert r.verdict == "PASS"
    assert r.route == "DEVELOPMENT"


def test_strained_relationship_triggers_monitoring():
    s = RuntimeSignal(strain=0.45, capacity=0.80, restoration=0.80, reversibility=0.90)
    r = relationship_exhaustion_guardian_243(s)
    assert r.verdict == "MONITOR"


def test_exhausted_relationship_triggers_restoration_review():
    s = RuntimeSignal(strain=0.90, capacity=0.20, restoration=0.20, reversibility=0.20, fragmentation_pressure=0.70)
    r = relationship_exhaustion_guardian_243(s)
    assert r.verdict == "RESTORE"
    assert r.state == "RELATIONSHIP_EXHAUSTION"


def test_exhaustion_prevents_premature_fragmentation():
    s = RuntimeSignal(strain=0.90, capacity=0.20, restoration=0.20, reversibility=0.20, fragmentation_pressure=0.55)
    r = relationship_exhaustion_guardian_243(s)
    assert r.route == "RESTORATION_FIELDS"


def test_fragmentation_releases_availability_only():
    s = RuntimeSignal(strain=0.9, restoration=0.1, fragmentation_pressure=0.95)
    r = fragmentation_risk_gate_243(s)
    assert r.verdict == "RELEASE_ONLY"
    assert "FRAGMENTATION_NOT_DEVELOPMENT" in r.flags


def test_availability_without_i_star_verification_fails():
    s = RuntimeSignal(released_capacity=0.80, i_star_alignment=0.40, phase_lock=0.40, identity_fingerprint_match=0.40)
    a = resource_availability_gate_243(s)
    v = reorganization_i_star_verification_243(s)
    assert a.verdict == "RELEASE_ONLY"
    assert v.verdict == "BLOCK"


def test_reorganization_with_i_star_verification_passes():
    s = RuntimeSignal(i_star_alignment=0.92, phase_lock=0.90, identity_fingerprint_match=0.91)
    r = reorganization_i_star_verification_243(s)
    assert r.verdict == "PASS"
    assert r.route == "LAWFUL_RELATIONSHIP_GATE"


def test_new_lawful_relationship_phase_locks_before_development():
    s = RuntimeSignal(phase_lock=0.91, i_star_alignment=0.91, identity_fingerprint_match=0.91)
    r = reorganization_i_star_verification_243(s)
    assert r.state == "NEW_LAWFUL_RELATIONSHIP"


def test_resource_continuity_persists_without_identity_continuity():
    s = RuntimeSignal(identity_fingerprint_match=0.20, resource_usefulness=0.80)
    r = resource_continuity_gate_243(s)
    assert r.verdict == "RELEASE_ONLY"
    assert "RESOURCE_CONTINUITY_ONLY" in r.flags


def test_identity_continuity_persists_according_to_kind():
    s = RuntimeSignal(identity_fingerprint_match=0.92, resource_usefulness=0.10)
    r = resource_continuity_gate_243(s)
    assert r.verdict == "PASS"
    assert "IDENTITY_CONTINUITY" in r.flags


def test_syntheos_probe_remains_proposed():
    s = RuntimeSignal(higher_order_coherence=1.0, relationship_operator_strength=1.0, phase_lock=1.0)
    r = syntheos_relationship_operator_probe_243(s)
    assert r.verdict == "PROPOSED"
    assert "NOT_CANONICAL_BY_DEFAULT" in r.flags


def test_full_runtime_boundary():
    s = RuntimeSignal(
        identity_preservation=0.95,
        non_sacrifice=0.94,
        coherence=0.88,
        mutual_participation=0.90,
        development_potential=0.86,
        capacity=0.35,
        strain=0.82,
        restoration=0.30,
        reversibility=0.42,
        fragmentation_pressure=0.76,
        released_capacity=0.65,
        i_star_alignment=0.90,
        phase_lock=0.88,
        identity_fingerprint_match=0.91,
        resource_usefulness=0.72,
    )
    payload = run_m085_lifecycle_runtime_243(s)
    assert payload["doctrine"]["fragmentation_classification"] == "release_only"
    assert payload["doctrine"]["c013_boundary"] == "PROPOSED / EXPERIMENTAL only"
