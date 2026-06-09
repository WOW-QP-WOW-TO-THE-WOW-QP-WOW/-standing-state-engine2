# temporal_provenance_243.py
# Standing State 243 — Temporal Provenance Weighting
#
# Purpose:
# Strengthen authority only through lawful recurrence across time.
#
# Rule:
# Time strengthens lawful recurrence.
# Time does not author identity.
#
# Requires:
# - admissibility_audit_243.py
# - sbp_synthesis_provenance.py
#
# Output:
# weighted temporal authority

import json
import math
import time
from pathlib import Path


PROVENANCE_FILE = Path(
    "sbp_provenance/synthesis_provenance.jsonl"
)

AUDIT_FILE = Path(
    "sbp_audit/admissibility_audit_report.jsonl"
)


HALF_LIFE_DAYS = 90

STATUS_WEIGHTS = {
    "HALT": 0.0,
    "RESTORE": 0.25,
    "ADMISSIBLE": 0.70,
    "PHASE_LOCKED": 1.0,
    "EXECUTE": 1.0,
}


def now():
    return time.time()


def load_jsonl(path):
    records = []

    if not path.exists():
        return records

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except Exception:
                continue

    return records


def temporal_decay(days_old):
    return math.exp(
        -math.log(2) * days_old / HALF_LIFE_DAYS
    )


def get_recent_audit_strength():
    audits = load_jsonl(AUDIT_FILE)

    if not audits:
        return 0.50

    latest = audits[-1]

    if latest["status"] == "EXECUTE":
        return 1.0

    if latest["status"] == "ADMISSIBLE":
        return 0.75

    if latest["status"] == "RESTORE":
        return 0.40

    return 0.0


def compute_temporal_weight(record):
    timestamp = record.get("timestamp", now())

    days_old = (
        now() - timestamp
    ) / 86400

    temporal_strength = temporal_decay(days_old)

    provenance_status = record.get(
        "status",
        "RESTORE"
    )

    provenance_weight = STATUS_WEIGHTS.get(
        provenance_status,
        0.25
    )

    overlap_score = record.get(
        "score",
        0.0
    )

    audit_strength = get_recent_audit_strength()

    authority_score = round(
        (
            overlap_score * 0.35
            + provenance_weight * 0.25
            + temporal_strength * 0.15
            + audit_strength * 0.25
        ),
        4,
    )

    return {
        "authority_score": authority_score,
        "temporal_strength": round(
            temporal_strength,
            4
        ),
        "days_old": round(
            days_old,
            2
        ),
        "audit_strength": audit_strength,
    }


def summarize():
    records = load_jsonl(
        PROVENANCE_FILE
    )

    if not records:
        print(
            "\nNo provenance records found."
        )
        return

    weighted = []

    for record in records:
        result = compute_temporal_weight(
            record
        )

        weighted.append(
            {
                **record,
                **result,
            }
        )

    weighted.sort(
        key=lambda x: x[
            "authority_score"
        ],
        reverse=True,
    )

    print(
        "\n=============================="
    )
    print(
        "TEMPORAL PROVENANCE WEIGHTING"
    )
    print(
        "=============================="
    )

    for item in weighted[:10]:
        print("\n---")
        print(
            "subsystem:",
            item.get(
                "subsystem",
                "unknown"
            )
        )
        print(
            "status:",
            item.get(
                "status"
            )
        )
        print(
            "jurisdiction:",
            item.get(
                "jurisdiction"
            )
        )
        print(
            "authority:",
            item[
                "authority_score"
            ]
        )
        print(
            "temporal:",
            item[
                "temporal_strength"
            ]
        )
        print(
            "audit:",
            item[
                "audit_strength"
            ]
        )
        print(
            "days old:",
            item[
                "days_old"
            ]
        )
        print(
            "purpose:",
            item.get(
                "purpose",
                "n/a"
            )
        )

    top = weighted[0]

    print(
        "\n=============================="
    )
    print(
        "TOP AUTHORITY"
    )
    print(
        "=============================="
    )

    print(
        "subsystem:",
        top.get(
            "subsystem"
        )
    )
    print(
        "authority:",
        top[
            "authority_score"
        ]
    )

    print(
        "\nTEMPORAL LAW:"
    )
    print(
        "Time strengthens lawful recurrence."
    )
    print(
        "Time does not author identity."
    )
    print(
        "Only admissible recurrence gains authority."
    )
    print(
        "I* remains invariant."
    )


def main():
    summarize()


if __name__ == "__main__":
    main()
