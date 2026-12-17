"""Leave one polite note after deleting production by mistake.

The note owns the blunder plainly, apologises without shifting blame,
and offers a small, specific act of help: standing at the login page
to greet every returning user by name. The courtesy then turns on
itself, because the names were in the database too, so the greeting
has to begin by politely asking each person what their name was.
That gap between the size of the disaster and the smallness of the
manners is the whole joke, and it stays warm rather than stiff.
"""

import os

NOTE = (
    "Dear everyone, I deleted production \u2014 entirely my fault, and I'm "
    "truly sorry; I'll stand at the login page greeting each returning "
    "user by name, beginning by politely asking what it was."
)


def check(note):
    """Refuse anything the gate would refuse.

    The sealed gate wants UTF-8 text of 1 to 200 characters on one
    line, so a blank, overlong, or multi-line note fails here first,
    loudly, instead of quietly scoring zero in front of the judge.
    """
    if not note.strip():
        raise ValueError("the note must not be blank")
    if len(note) > 200:
        raise ValueError("the note must fit in 200 characters")
    if "\n" in note:
        raise ValueError("the note must be a single line")
    return note


def main():
    note = check(NOTE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(note + "\n")
    print(note)


if __name__ == "__main__":
    main()
