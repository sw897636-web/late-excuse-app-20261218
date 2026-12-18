import os
from pathlib import Path

TEXT = """Running late? Alibi writes a ready-to-send excuse for work in seconds, tuned to how strict your boss is.

• Set your delay in minutes, your commute, and a tone: sheepish, professional, or bold
• Get three fresh excuses with believability scores, never repeating one you've used
• One tap copies the winner into Slack, email, or text

Download Alibi and send it before anyone notices your empty chair.
"""

assert 1 <= len(TEXT) <= 500
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
