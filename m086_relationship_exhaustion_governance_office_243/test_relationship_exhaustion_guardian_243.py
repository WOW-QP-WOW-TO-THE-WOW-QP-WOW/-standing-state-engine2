from relationship_exhaustion_guardian_243 import (
    RelationshipExhaustionSignal,
    relationship_exhaustion_guardian_243,
)


def test_coherent_relationship_continues_development():
    r = relationship_exhaustion_guardian_243(RelationshipExhaustionSignal(
        relationship_load=0.20,
        relationship_capacity=0.90,
        restoration_available=0.95,
        reversibility=0.95,
        participation_symmetry=0.95,
        developmental_return=0.90,
        identity_preservation=0.98,
        fragmentation_pressure=0.05,
    ))
    assert r.verdict == "COHERENT"
    assert r.route == "CONTINUE_DEVELOPMENT"


def test_strain_monitors_before_exhaustion():
    r = relationship_exhaustion_guardian_243(RelationshipExhaustionSignal(
        relationship_load=0.62,
        relationship_capacity=0.78,
        restoration_available=0.80,
        reversibility=0.82,
        participation_symmetry=0.86,
        developmental_return=0.82,
        identity_preservation=0.96,
        fragmentation_pressure=0.20,
    ))
    assert r.verdict == "STRAIN_MONITOR"
    assert "STRAIN_VISIBLE" in r.flags


def test_exhaustion_routes_to_preservation():
    r = relationship_exhaustion_guardian_243(RelationshipExhaustionSignal(
        relationship_load=0.86,
        relationship_capacity=0.42,
        restoration_available=0.50,
        reversibility=0.52,
        participation_symmetry=0.61,
        developmental_return=0.55,
        identity_preservation=0.92,
        fragmentation_pressure=0.55,
    ))
    assert r.verdict == "PRESERVATION_ROUTE"
    assert r.state == "EXHAUSTED"
    assert "EXHAUSTION_GOVERNANCE_ACTIVE" in r.flags


def test_pre_fragmentation_never_growth():
    r = relationship_exhaustion_guardian_243(RelationshipExhaustionSignal(
        relationship_load=0.95,
        relationship_capacity=0.20,
        restoration_available=0.25,
        reversibility=0.20,
        participation_symmetry=0.40,
        developmental_return=0.25,
        identity_preservation=0.84,
        fragmentation_pressure=0.88,
    ))
    assert r.verdict == "FRAGMENTATION_RISK"
    assert "FRAGMENTATION_NOT_DEVELOPMENT" in r.flags
    assert "RELEASE_ONLY_IF_FRAGMENTATION_OCCURS" in r.flags


def test_identity_review_flag_but_not_identity_replacement():
    r = relationship_exhaustion_guardian_243(RelationshipExhaustionSignal(
        relationship_load=0.70,
        relationship_capacity=0.60,
        identity_preservation=0.70,
        developmental_return=0.60,
        participation_symmetry=0.70,
        restoration_available=0.70,
        reversibility=0.70,
        fragmentation_pressure=0.40,
    ))
    assert "IDENTITY_PRESERVATION_REVIEW" in r.flags
    assert "REPLACEMENT" not in " ".join(r.flags)


def test_rc_rl_remain_inquiry_variables():
    r = relationship_exhaustion_guardian_243(RelationshipExhaustionSignal())
    assert r.m086_status == "CONSTRUCT"
    assert r.rc_status == "INQUIRY_VARIABLE"
