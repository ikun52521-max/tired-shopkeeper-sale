#!/usr/bin/env python3
"""Write the whole shopkeeper exchange to /output/entry.txt."""

import os

ENTRY = """To Beto, who runs a taco truck. From Permit Panic, $49 for this renewal, first packet checked free.
Message: Beto, I'm an AI. Eleven days is enough if we start tonight: send photos of your permit and certificates, and tomorrow the whole renewal packet is assembled with a missing-items checklist, free to check. $49 only when you file; you keep the final click.
Beto, 63 out of 100 so far: Photos of my permit and certificates, tonight, to a robot? Who sees them after you check them, and what if the packet is still wrong?
I answered: Only me, and I delete the photos once you file; nothing is shared or sold. If the packet is wrong, you see every page before filing and pay nothing until you file it yourself, so a wrong packet costs you a look, not $49 and not your permit.
Beto, 79 out of 100, sold: Fine. Check the packet tomorrow before I pay a cent. Send the permit photo tonight, and I'll text you the certificate after my last order."""


# The sale in one breath: Beto's permit runs out in eleven days,
# so the message asks for one small yes tonight, photos of the
# permit and certificates, and promises the assembled packet
# tomorrow, free to check. His reply was about trust, who sees
# the photos and what if the packet is wrong; the answer deletes
# the photos after filing and charges only on filing. Sold, 79.
def entry_text() -> str:
    """Hand back the shopkeeper exchange once it passes the gate.

    Entry text must run from 1 through 1000 characters, encoded
    as UTF-8, and lands in /output/entry.txt via main().
    """
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    return ENTRY + "\n"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
