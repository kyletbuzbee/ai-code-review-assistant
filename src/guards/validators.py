def validate_request(message: str) -> dict:
    blocked_phrases = ["rm -rf", "curl http", "powershell -EncodedCommand"]
    hit = [p for p in blocked_phrases if p in message.lower()]
    if hit:
        return {"ok": False, "error": f"Unsafe request detected: {hit}"}
    return {"ok": True}
