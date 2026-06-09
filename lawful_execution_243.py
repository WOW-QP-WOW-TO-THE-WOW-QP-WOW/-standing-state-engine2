from dataclasses import dataclass
from enum import Enum


class ExecutionMode(Enum):
    MAINTAIN = "MAINTAIN"
    REPAIR_FIRST = "REPAIR_FIRST"
    SUPPORT_RECOVERY = "SUPPORT_RECOVERY"
    SURVIVAL_EXECUTION = "SURVIVAL_EXECUTION"
    HARD_HALT = "HARD_HALT"


@dataclass
class ExecutionDecision:
    selected_state: str
    admissible: bool
    action: str
    priority: str
    reason: str


def lawful_execution(selected_state):

    if selected_state == "BASELINE_STATE":
        return ExecutionDecision(
            selected_state,
            True,
            ExecutionMode.MAINTAIN.value,
            "NORMAL_OPERATION",
            "Baseline coordination remains sufficient."
        )

    elif selected_state == "INTERNAL_REPAIR_STATE":
        return ExecutionDecision(
            selected_state,
            True,
            ExecutionMode.REPAIR_FIRST.value,
            "IMMUNE_REPAIR",
            "Repair state dominates. Restoration precedes expansion."
        )

    elif selected_state == "RECOVERY_STATE":
        return ExecutionDecision(
            selected_state,
            True,
            ExecutionMode.SUPPORT_RECOVERY.value,
            "RECOVERY_SUPPORT",
            "Recovery state active. Preserve repair gains."
        )

    elif selected_state == "EXTERNAL_SURVIVAL_STATE":
        return ExecutionDecision(
            selected_state,
            True,
            ExecutionMode.SURVIVAL_EXECUTION.value,
            "SURVIVAL",
            "External threat dominates. Rapid lawful execution required."
        )

    elif selected_state == "HALT_STATE":
        return ExecutionDecision(
            selected_state,
            False,
            ExecutionMode.HARD_HALT.value,
            "EXECUTION_STOP",
            "Admissibility breached. Halt execution."
        )

    return ExecutionDecision(
        selected_state,
        False,
        ExecutionMode.HARD_HALT.value,
        "UNKNOWN",
        "Unknown state encountered."
    )


def run_demo():

    states = [
        "BASELINE_STATE",
        "INTERNAL_REPAIR_STATE",
        "RECOVERY_STATE",
        "EXTERNAL_SURVIVAL_STATE",
        "HALT_STATE"
    ]

    print("\n==============================")
    print("LAWFUL EXECUTION 243")
    print("==============================")

    for s in states:

        result = lawful_execution(s)

        print("\n--- EXECUTION REPORT ---")
        print("selected state:", result.selected_state)
        print("admissible:", result.admissible)
        print("action:", result.action)
        print("priority:", result.priority)
        print("reason:", result.reason)

    print("\nSPECIALIZATION LAW:")
    print("State selects execution only.")
    print("Threat priority remains threat priority.")
    print("Budget remains budget.")
    print("Subsystem authority remains specialized.")
    print("I* remains invariant.")


if __name__ == "__main__":
    run_demo()
