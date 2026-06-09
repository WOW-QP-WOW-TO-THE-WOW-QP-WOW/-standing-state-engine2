# engine2_connectivity_restoration_governor.py
# Engine 2 — Connectivity Restoration Governor
# Upgrade: RESTORE ladder memory + persistent disk memory

from dataclasses import dataclass, field, asdict
from enum import Enum
import json
import os
import time


MEMORY_FILE = "connectivity_restore_memory.json"


class NetworkMode(Enum):
    WIFI = "wifi"
    CELLULAR = "cellular"
    UNKNOWN = "unknown"


class RestoreAction(Enum):
    STAND = "STAND"
    SOFT_RENEW = "SOFT_RENEW"
    SWITCH_PATH = "SWITCH_PATH"
    RADIO_RESET = "RADIO_RESET"
    HALT = "HALT"


@dataclass
class NetworkSignal:
    mode: NetworkMode
    wifi_strength: float
    cellular_strength: float
    latency_ms: float
    packet_success: float
    dns_success: bool
    seconds_since_success: float


@dataclass
class RestoreAttempt:
    attempt_number: int
    action: RestoreAction
    coherence_score: float
    timestamp: float
    reason: str


@dataclass
class ConnectivityState:
    coherence_score: float
    stale_attachment: bool
    recommended_action: RestoreAction
    reason: str
    restore_attempts: list[RestoreAttempt] = field(default_factory=list)


class ConnectivityRestorationGovernor:
    """
    Engine 2 principle:
    Displayed connection does not equal operational connection.

    Upgrade:
    RESTORE ladder memory is now persisted to disk.

    This allows Android / Termux / runtime restarts to reload prior failure patterns
    instead of forgetting the last restoration sequence.
    """

    def __init__(self, memory_file: str = MEMORY_FILE):
        self.memory_file = memory_file
        self.last_success_time = time.time()
        self.restore_attempts: list[RestoreAttempt] = []
        self.load_memory()

    def compute_coherence(self, signal: NetworkSignal) -> float:
        latency_score = max(0.0, 1.0 - (signal.latency_ms / 1000.0))
        dns_score = 1.0 if signal.dns_success else 0.0

        if signal.mode == NetworkMode.WIFI:
            carrier_score = signal.wifi_strength
        elif signal.mode == NetworkMode.CELLULAR:
            carrier_score = signal.cellular_strength
        else:
            carrier_score = 0.0

        coherence = (
            0.30 * carrier_score +
            0.30 * signal.packet_success +
            0.20 * latency_score +
            0.20 * dns_score
        )

        return round(max(0.0, min(1.0, coherence)), 3)

    def detect_stale_attachment(self, signal: NetworkSignal, coherence: float) -> bool:
        return (
            coherence < 0.45
            or signal.seconds_since_success > 20
            or signal.packet_success < 0.50
            or not signal.dns_success
        )

    def last_attempt_action(self) -> RestoreAction | None:
        if not self.restore_attempts:
            return None
        return self.restore_attempts[-1].action

    def choose_restore_action(self, signal: NetworkSignal, coherence: float) -> tuple[RestoreAction, str]:
        last_action = self.last_attempt_action()

        if last_action is None:
            if signal.mode == NetworkMode.WIFI and signal.cellular_strength > signal.wifi_strength:
                return (
                    RestoreAction.SWITCH_PATH,
                    "Attempt 1: Wi-Fi appears stale. Switch cleanly to cellular."
                )

            return (
                RestoreAction.SOFT_RENEW,
                "Attempt 1: Early drift detected. Renew IP/DNS and retest."
            )

        if last_action in {RestoreAction.SOFT_RENEW, RestoreAction.SWITCH_PATH}:
            return (
                RestoreAction.RADIO_RESET,
                "Attempt 2: Prior correction did not restore coherence. Controlled radio reset recommended."
            )

        if last_action == RestoreAction.RADIO_RESET:
            return (
                RestoreAction.HALT,
                "Attempt 3: Radio reset did not restore coherence. Halt retries and require manual review."
            )

        return (
            RestoreAction.HALT,
            "HALT: Restoration ladder exhausted."
        )

    def record_attempt(self, action: RestoreAction, coherence: float, reason: str) -> None:
        if action == RestoreAction.STAND:
            self.restore_attempts.clear()
            self.save_memory()
            return

        attempt = RestoreAttempt(
            attempt_number=len(self.restore_attempts) + 1,
            action=action,
            coherence_score=coherence,
            timestamp=time.time(),
            reason=reason
        )

        self.restore_attempts.append(attempt)
        self.save_memory()

    def save_memory(self) -> None:
        data = {
            "memory_file": self.memory_file,
            "saved_at": time.time(),
            "restore_attempts": [
                {
                    "attempt_number": attempt.attempt_number,
                    "action": attempt.action.value,
                    "coherence_score": attempt.coherence_score,
                    "timestamp": attempt.timestamp,
                    "reason": attempt.reason,
                }
                for attempt in self.restore_attempts
            ],
        }

        with open(self.memory_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def load_memory(self) -> None:
        if not os.path.exists(self.memory_file):
            self.restore_attempts = []
            return

        try:
            with open(self.memory_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.restore_attempts = [
                RestoreAttempt(
                    attempt_number=item["attempt_number"],
                    action=RestoreAction(item["action"]),
                    coherence_score=item["coherence_score"],
                    timestamp=item["timestamp"],
                    reason=item["reason"],
                )
                for item in data.get("restore_attempts", [])
            ]

        except Exception:
            self.restore_attempts = []

    def recommend_restore_action(self, signal: NetworkSignal) -> ConnectivityState:
        coherence = self.compute_coherence(signal)
        stale = self.detect_stale_attachment(signal, coherence)

        if not stale:
            self.record_attempt(RestoreAction.STAND, coherence, "Network restored.")
            return ConnectivityState(
                coherence_score=coherence,
                stale_attachment=False,
                recommended_action=RestoreAction.STAND,
                reason="Network path is coherent. Restore ladder cleared.",
                restore_attempts=self.restore_attempts.copy()
            )

        action, reason = self.choose_restore_action(signal, coherence)
        self.record_attempt(action, coherence, reason)

        return ConnectivityState(
            coherence_score=coherence,
            stale_attachment=True,
            recommended_action=action,
            reason=reason,
            restore_attempts=self.restore_attempts.copy()
        )


if __name__ == "__main__":
    governor = ConnectivityRestorationGovernor()

    failed_wifi_signal = NetworkSignal(
        mode=NetworkMode.WIFI,
        wifi_strength=0.72,
        cellular_strength=0.88,
        latency_ms=1400,
        packet_success=0.20,
        dns_success=False,
        seconds_since_success=26
    )

    recovered_signal = NetworkSignal(
        mode=NetworkMode.CELLULAR,
        wifi_strength=0.10,
        cellular_strength=0.95,
        latency_ms=80,
        packet_success=0.98,
        dns_success=True,
        seconds_since_success=1
    )

    print("ENGINE 2 CONNECTIVITY RECOVERY CLEAR TEST")
    print("-----------------------------------------")

    print(f"Loaded Attempts From Disk: {len(governor.restore_attempts)}")

    failed_state = governor.recommend_restore_action(failed_wifi_signal)

    print("\nFAILED STATE")
    print("------------")
    print(f"Coherence Score: {failed_state.coherence_score}")
    print(f"Stale Attachment: {failed_state.stale_attachment}")
    print(f"Recommended Action: {failed_state.recommended_action.value}")
    print(f"Reason: {failed_state.reason}")

    recovered_state = governor.recommend_restore_action(recovered_signal)

    print("\nRECOVERED STATE")
    print("---------------")
    print(f"Coherence Score: {recovered_state.coherence_score}")
    print(f"Stale Attachment: {recovered_state.stale_attachment}")
    print(f"Recommended Action: {recovered_state.recommended_action.value}")
    print(f"Reason: {recovered_state.reason}")

    print("\nRESTORE MEMORY AFTER RECOVERY")
    print("-----------------------------")
    print(f"Attempts Remaining: {len(governor.restore_attempts)}")

    if len(governor.restore_attempts) == 0:
        print("RECOVERY_CLEAR_MEMORY_PASS")
    else:
        print("RECOVERY_CLEAR_MEMORY_FAIL")

    print(f"\nMemory File: {MEMORY_FILE}")
