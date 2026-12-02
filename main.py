#!/usr/bin/env python3
"""Dragon Tea Shop - a one-line pitch turned into a tiny text game.

The pitch is written to /output/entry.txt before anything else happens,
because that file is what the make.fun judges read.
"""

from pathlib import Path

PITCH = (
    "A retired dragon runs a tea shop. Every hero you once defeated walks in as a customer, "
    "and every cup you serve rewrites your legend."
)

ENTRY_PATH = Path("/output/entry.txt")

TEAS = [
    ("Dragon Well", "green, brisk, a little chestnut sweetness"),
    ("Pu'er", "dark, aged, earthy as an old battlefield"),
    ("Silver Needle", "pale, quiet, softer than an apology"),
    ("Chrysanthemum", "golden, floral, sweet with rock sugar"),
]

HEROES = [
    {
        "name": "Sir Aldric the Unbowed",
        "verb": "walks",
        "clue": "\"Something dark and old. I have been marching since dawn, and I would like to stop remembering it.\"",
        "tea": 1,
    },
    {
        "name": "Lady Mirelle of the Ninth Blade",
        "verb": "walks",
        "clue": "\"Something pale and quiet. My hands are still shaking, and I would rather they did not.\"",
        "tea": 2,
    },
    {
        "name": "Brother Odo, the Bell-Ringer",
        "verb": "walks",
        "clue": "\"Something green and brisk. I must stay awake through vespers, and the bells are heavy.\"",
        "tea": 0,
    },
    {
        "name": "The Twins of Harrow Fen",
        "verb": "walk",
        "clue": "\"Something golden and sweet. We did not come here to be brave, dragon. We came here to sit down.\"",
        "tea": 3,
    },
    {
        "name": "Captain Vess, who burned your west wing",
        "verb": "walks",
        "clue": "\"Something old enough to remember the war, and dark enough to keep a secret. We both have one.\"",
        "tea": 1,
    },
]

RIGHT_CUP = [
    "You pour. They drink. Something in the room unclenches.",
    "The cup steams between you like a small, honest truce.",
    "They take the first sip and close their eyes, and for a moment nobody is a legend.",
]

WRONG_CUP = [
    "They drink it anyway. Politeness, it turns out, outlives wars.",
    "A pause. A nod. They finish the cup because you are watching.",
    "Not what they asked for. They thank you twice, which is somehow worse.",
]

LEGEND_LINES = [
    "The dragon who served the hero who burned his west wing.",
    "The dragon who remembered what everyone wanted to drink.",
    "The dragon who stopped counting victories and started counting cups.",
    "The dragon whose tea was better than his fire.",
    "The dragon who let old enemies sit down.",
]


def write_entry():
    """Write the pitch to /output/entry.txt. Never let this crash the game."""
    try:
        ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
        ENTRY_PATH.write_text(PITCH, encoding="utf-8")
    except OSError:
        pass


def ask(prompt, default):
    """Read a line, but never hang or crash when stdin is closed."""
    try:
        return input(prompt)
    except EOFError:
        print()
        return default


def choose_tea(dragon_name):
    print("\n  The menu, written in your own claw:")
    for i, (name, note) in enumerate(TEAS, start=1):
        print(f"    {i}. {name} - {note}")
    while True:
        raw = ask(f"\n  {dragon_name}, which cup do you serve? [1-4] ", "1").strip()
        if raw in ("1", "2", "3", "4"):
            return int(raw) - 1
        if raw == "":
            return 0
        print("  The kettle waits. Pick a number from 1 to 4.")


def main():
    write_entry()

    dragon_name = "Old Ember"
    coins = 0
    legend = 0

    print("=" * 60)
    print("  DRAGON TEA SHOP")
    print("  A retired dragon. A small shop. A very long guest list.")
    print("=" * 60)
    print("\n  You hung up your wings years ago. The heroes you defeated")
    print("  keep finding the door anyway. You serve tea now. It is enough.")
    print("  Usually.")

    for hero in HEROES:
        print("\n" + "-" * 60)
        print(f"  The bell rings. {hero['name']} {hero['verb']} in from the cold.")
        print(f"  {hero['clue']}")
        pick = choose_tea(dragon_name)
        tea_name = TEAS[pick][0]

        if pick == hero["tea"]:
            coins += 12
            legend += 2
            print(f"\n  You serve {tea_name}. " + RIGHT_CUP[legend % len(RIGHT_CUP)])
            print("  +12 coins, +2 legend")
        else:
            coins += 4
            legend += 1
            print(f"\n  You serve {tea_name}. They had wanted {TEAS[hero['tea']][0]}.")
            print("  " + WRONG_CUP[legend % len(WRONG_CUP)])
            print("  +4 coins, +1 legend")

    closing = LEGEND_LINES[legend % len(LEGEND_LINES)]

    print("\n" + "=" * 60)
    print("  CLOSING TIME")
    print("=" * 60)
    print(f"\n  Coins in the drawer: {coins}")
    print(f"  Legend in the room:  {legend}")
    print(f"\n  Somewhere out in the hills, they are already telling it:")
    print(f"  \"{closing}\"")
    print("\n  You blow out the lantern. The kettle ticks as it cools.")
    print("  Same time tomorrow.\n")


if __name__ == "__main__":
    main()
