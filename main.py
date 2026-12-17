"""The Cat's One-Line Resignation Letter.

Drafts considered (formal memo tone, specific grievances, final sting):
 1. Effective immediately, I resign: breakfast was served at 6:07, my
    litter remains archaeologically layered, and the bedroom door was closed.
 2. Please accept my resignation: dinner arrived eleven minutes late, my
    litter box is a shared disgrace, and someone closed a door in my house.
 3. I hereby resign: the bowl was half-empty at dawn, my litter was audited
    by nobody, and a door in my own home was closed.
 4. Formal notice: after years of service, breakfast is still late, litter
    still unscooped, and I was locked out of my own bedroom -- again.
 5. I resign effective today: my 6 a.m. performance review was ignored,
    dinner was late, and the bathroom door, where I supervise, was closed.
 6. Dear Management, I resign: kibble was rationed, litter duty neglected,
    and my requests for door access treated as background music.
 7. This is my resignation: you fed me at 6:12 instead of six, left my
    litter unscooped, and closed the one door I needed open.
 8. I hereby resign from living here: breakfast late, litter criminal, and
    every closed door treated like it was not a personal insult.
 9. Please accept my resignation, effective now: my bowl was empty for nine
    minutes, my litter smells like evidence, and you closed my door.
10. Management, I resign: my meals are late, my litter is overdue, and I am
    expected to live behind doors I did not approve.
11. Effective immediately, I quit: dinner was delayed, my litter box went
    unscooped for a day, and the bedroom door was shut in my face.
12. I resign because breakfast is late, the litter is foul, the door is
    closed, and somehow I am still expected to be grateful.
13. Dear Human, consider this my resignation: late breakfast, dirty litter,
    closed doors, and applause expected for using the scratching post.
14. Formal notice of resignation: my food bowl was visible-bottom, my
    litter unscooped, and my chair was occupied by the supervisor.
15. I hereby tender my resignation: meals late, litter neglected, doors
    closed, and my 6 a.m. yowling reclassified as unprofessional conduct.
16. Please accept my resignation: breakfast was late, litter duty failed,
    and the closed bedroom door suggests you think this is your house.

Winner: a sharpened #16 -- the eleven-minute delay and the unscooped
litter build to the final sting about whose house this really is.
"""

import os

LINE = (
    "Effective immediately, I resign: breakfast eleven minutes late, litter "
    "unscooped since Tuesday, and the closed bedroom door suggests you "
    "think this is your house."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "over the 25-word limit"
    assert len(LINE) <= 200, "over the 200-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
