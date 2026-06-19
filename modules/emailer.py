"""Bonus: send the generated summary report via SMTP.

Configure SMTP_* environment variables OR edit CONFIG below.
Nothing is sent automatically — must be invoked explicitly.
"""
import os
import smtplib
import ssl
from email.message import EmailMessage

CONFIG = {
    "SMTP_HOST": os.getenv("SMTP_HOST", "smtp.gmail.com"),
    "SMTP_PORT": int(os.getenv("SMTP_PORT", "465")),
    "SMTP_USER": os.getenv("SMTP_USER", ""),
    "SMTP_PASS": os.getenv("SMTP_PASS", ""),
    "FROM_ADDR": os.getenv("SMTP_FROM", ""),
}


def send_report(to_addr: str, subject: str, body: str, attachment_path: str) -> None:
    cfg = CONFIG
    if not (cfg["SMTP_USER"] and cfg["SMTP_PASS"] and cfg["FROM_ADDR"]):
        raise RuntimeError(
            "SMTP not configured. Set SMTP_USER, SMTP_PASS, SMTP_FROM env vars."
        )

    msg = EmailMessage()
    msg["From"] = cfg["FROM_ADDR"]
    msg["To"] = to_addr
    msg["Subject"] = subject
    msg.set_content(body)

    if attachment_path and os.path.exists(attachment_path):
        with open(attachment_path, "rb") as f:
            data = f.read()
        msg.add_attachment(
            data, maintype="text", subtype="plain",
            filename=os.path.basename(attachment_path),
        )

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(cfg["SMTP_HOST"], cfg["SMTP_PORT"], context=context) as server:
        server.login(cfg["SMTP_USER"], cfg["SMTP_PASS"])
        server.send_message(msg)
