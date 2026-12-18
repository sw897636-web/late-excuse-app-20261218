import os
from pathlib import Path

TEXT = """Late again? Alibi crafts a believable excuse for work in seconds, matched to exactly how late you are and how strict your boss is.

• Pick your delay in minutes, commute, and tone — sheepish, professional, or bold
• Get three fresh excuses with a believability score, never repeating past ones
• One tap copies a ready-to-send message for Slack, email, or text

Download Alibi and walk in late with a story that holds up.
"""

assert 1 <= len(TEXT) <= 500
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
