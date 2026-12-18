import os
from pathlib import Path

TEXT = """Running late? Alibi writes a ready-to-send excuse for work in seconds, tuned to your minutes, your commute, and how strict your boss is.

• Pick sheepish, professional, or bold; get three fresh options with believability scores
• Never repeats one you've used, so every story stays new
• One tap copies it straight into Slack, email, or text

Download Alibi and have the right message sent before anyone notices your empty chair.
"""

assert 1 <= len(TEXT) <= 500
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
