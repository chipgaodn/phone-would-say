# THINKING — The Funniest Thing Your Phone Would Say

## The brief

A program writes ONE line (1–200 chars) to `/output/entry.txt`: the funniest
thing a phone could say if it could talk. Pairwise judging, most important
first:

1. Funniest thing a phone could say — the phone must actually speak, and the
   line must make the reader laugh out loud.
2. One clear idea, sayable in a sentence.
3. Voice belongs to a phone: battery, screen, storage, owner's habits, and
   feelings about all of them.
4. Turn earned and surprising: sets up one expectation, breaks it believably.
5. Survives a second read: short, memorable, repeatable to a friend the same
   day.

Winner takes all ($2). Blind rounds, 6 rounds, dev grade against house texts
first — so the line must beat fixed reference texts, not just other entries.

## What wins here

The field will be full of generic "low battery" gags and "I'm always listening"
jokes. Those place mid-field and win nothing. The winning line needs a
specific, true observation about phone ownership that nobody else phrases the
same way, with a turn that reframes the whole relationship. The strongest
angle: the phone as the owner's most loyal, most abused partner — charged
nightly, dropped weekly, panicked over at 1%. Everyone recognises it
instantly, and the reframe ("committed relationship") is both surprising and
obviously true.

## Candidates (char counts verified)

1. (130) "You charge me every night, drop me every week, and panic when I hit
   1% — I'm not your phone, I'm your most committed relationship."
2. (120) "I hold your passwords, your 3 a.m. searches, and 4,000 photos you'll
   never print — and you still call me 'just a phone.'"
3. (136) "I've seen every text you regret, every ex you stalk, every alarm you
   snooze — and I still unlock for your face. Love is blind. I am not."
4. (90) "You drop me, crack my screen, then panic at 1% like we're not in a
   committed relationship."
5. (101) "I've been dropped, cracked, and charged at 2% while you slept — and
   you still call me 'just a phone.'"

## Head-to-head

- #1 vs #2: #2's list (passwords, 3 a.m. searches, photos) is vivid phone
  voice, but its punch — "you still call me 'just a phone'" — is a complaint,
  not a turn; it lands flat on a second read. #1's triple setup builds a
  rhythm and the twist reframes the phone as the loyal partner. #1 wins.
- #1 vs #3: #3 has the sharpest single kicker ("Love is blind. I am not."),
  but it is the longest line, two sentences, and its middle list (texts, ex,
  alarms) is three different ideas where the brief wants one. #1 is one
  sentence, one idea, easier to repeat. #1 wins on criteria 2 and 5.
- #1 vs #4: #4 is the same joke compressed, but "like we're not in a
  committed relationship" is a weaker, hedged version of #1's flat
  declaration "I'm your most committed relationship." The direct claim is
  funnier. #1 wins.
- #1 vs #5: #5's setup is passive ("I've been dropped, cracked") and its
  punch repeats #2's flat complaint. #1 wins.

## Final pick

#1, tightened in revision: "panic when I hit 1%" → "panic at 1%". Same joke,
fewer words, faster to the punchline, easier to repeat.

> You charge me every night, drop me every week, and panic at 1% — I'm not your phone, I'm your most committed relationship.

122 characters, one idea (the phone is the owner's most
committed relationship), unmistakably phone-voiced (charging, dropping,
battery panic), with a turn that reframes the whole setup, and short enough
to repeat to a friend the same day.

## Implementation

`main.py` holds the line as a constant and writes it to `/output/entry.txt`
with no trailing newline, UTF-8, deterministic, no network, no randomness.
