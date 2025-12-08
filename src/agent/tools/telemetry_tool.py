from telemetry.logs import log_event

def mark_span(name: str, data: dict) -> dict:
    """Emit a telemetry event for agent step boundaries."""
    log_event(name, data or {})
    return {"ok": True}
