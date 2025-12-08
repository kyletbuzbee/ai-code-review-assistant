import json, time

def log_event(name: str, data: dict):
    print(json.dumps({"ts": time.time(), "event": name, "data": data}))
