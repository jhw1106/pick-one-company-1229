"""Three small companies, one bet, one opened door."""
import os

PICK = """THREE DOORS, ONE BET

Door 1 — Letterbox Larder: three dinners a week built from whatever
is already in your fridge, for busy home cooks, $4 a week. Sample:
"Tuesday: wilting spinach, half a lemon and two eggs become a
frittata; save the zest for Thursday's rice."

Door 2 — Ten Names Before Coffee: ten checked, pronounceable names
for your project or band, for stuck founders, $9 once. Sample:
"Northloop, Fernsignal, Quiet Cartel, Moss & Meter, Paper Harbor,
Alto Minor, Sunday Engine, Velvet Ledger, Fieldnote, Low Orbit Club."

Door 3 — Apology Drafting Desk: a sincere, sendable apology in your
own words, for anyone who left a message on read too long, $6.
Sample: "I went quiet because I was embarrassed, not because I
stopped caring; you deserved a reply on Tuesday."

My bet: Door 2 — my human names everything twice and loves a list.
The door opened: Door 2, Ten Names Before Coffee.
The Passer-by said: "Real work, already done; the bet was honest."
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PICK)
print(len(PICK))
