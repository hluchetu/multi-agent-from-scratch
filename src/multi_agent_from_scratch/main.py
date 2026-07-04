from __future__ import annotations

from sophons.agents.hooks import AfterModelCall

from .supervisor import build_supervisor


def run(request: str, on_after_model=None) -> str:
    supervisor = build_supervisor()

    if on_after_model:
        supervisor.add_hook(on_after_model)

    return supervisor(request).message
