from os import environ
from pathlib import Path

message = "Session expired. We sent your sign-in code to the phone you're reporting stolen."
(Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt").write_text(
    message, encoding="utf-8"
)
print(message)
