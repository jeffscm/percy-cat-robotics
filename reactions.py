"""Replay a small part of Percy Cat's reaction policy with synthetic inputs."""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Suggestion:
    action: str
    expires: int
    generation: int


@dataclass(frozen=True)
class Tick:
    now: int
    generation: int
    paused: bool = False
    elapsed: int = 1


def decide(proposal, tick):
    if proposal.expires <= tick.now:
        return "expired"
    if proposal.generation != tick.generation:
        return "control_changed"
    if tick.paused:
        return "stopped"
    if tick.elapsed != 1:
        return "delayed_tick"
    if proposal.action != "rest":
        return "unsupported_action"
    return "rest"


def replay():
    proposal = Suggestion("rest", expires=12, generation=3)
    tick = Tick(now=10, generation=3)
    cases = [
        ("Current suggestion", proposal, tick, "rest"),
        ("At expiry", proposal, replace(tick, now=12), "expired"),
        ("Controls changed", proposal, replace(tick, generation=4), "control_changed"),
        ("Paused", proposal, replace(tick, paused=True), "stopped"),
        ("Delayed tick", proposal, replace(tick, elapsed=2), "delayed_tick"),
        ("Unknown action", replace(proposal, action="dance"), tick, "unsupported_action"),
    ]
    for label, suggestion, state, expected in cases:
        result = decide(suggestion, state)
        if result != expected:
            raise AssertionError(f"{label}: expected {expected}, got {result}")
        print(f"{label:20} {result}")


if __name__ == "__main__":
    replay()
