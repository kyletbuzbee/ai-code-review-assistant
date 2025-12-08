def check_write_file(path: str, content: str) -> dict:
    if len(content) > 200_000:
        return {"ok": False, "require_confirmation": True, "reason": "Large write"}
    sensitive = any(s in path.lower() for s in [".env", "id_rsa", "credentials"])
    if sensitive:
        return {"ok": False, "reason": "Sensitive target"}
    return {"ok": True}
