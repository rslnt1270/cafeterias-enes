"""Generación de códigos QR (RF-03)."""
import io
import os
import secrets

import qrcode

PUBLIC_BASE_URL = os.getenv("PUBLIC_BASE_URL", "http://localhost:8000")


def new_token(n_bytes: int = 16) -> str:
    """Token URL-safe para un survey_id."""
    return secrets.token_urlsafe(n_bytes)


def survey_url(qr_token: str) -> str:
    """URL pública que se codifica en el QR."""
    return f"{PUBLIC_BASE_URL}/r/{qr_token}"


def render_png(payload: str) -> bytes:
    img = qrcode.make(payload)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()
