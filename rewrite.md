# Step 3: rewrite

Reached from `SKILL.md` once the audit is complete. The audit is the work order: each row gets fixed, each **keep** line stays word for word. Where a keep line contains a flagged mark, such as an em dash, fix that mark and leave the words.

## How to fix a row

- **Apply the fix written under that tell's heading** in `references/tells/`. A tell is removed, and the plain statement takes its place: "it's not X, it's Y" becomes Y, a slogan ending gives way to the last concrete sentence.
- **Concrete verbs.** Write what the person or thing does. "I leverage three habits" becomes "I grind the beans, stand at the window, and leave my phone alone."
- **Every fact comes from the draft.** Where a concrete version needs a number, a name or an action the draft does not give, write the plainest reading and list the gap under "Needs from you".
- **Length follows load.** The sentence with the most to say runs long, a beat stays a beat. `references/tells/rhythm.md` has the method.
- **This writer's voice.** Match `references/my-voice.md` and the samples: their words, their bluntness, their jokes, how they open and close. With neither, keep the voice already in the draft. "I think" and "honestly" stay where they are how the person talks.
- **Touch only what the audit flagged.** Meaning and order stay. The text gets shorter where a tell is deleted, and that is fine.

## Check the rewrite

Run `scripts/scan.py` on the rewrite. Rewrites grow fresh tells, usually a new "not X but Y" or a tidy group of three. Fix and scan again. A library word the user really uses can stay, named as kept.

## Output

```
## Pass 2: rewrite

<the full rewritten text, ready to copy>

**What changed**
- 3 to 5 short lines, each naming a tell and what replaced it
Rows fixed: 1–11. Kept: 12, "honestly" (it is how you talk).

Sentence lengths: before 8 · 8 · 8 · 8 · 8 → after 5 · 5 · 23 · 2 · 2
Needs from you: <the facts the text needs, or leave this line out>
```

Done when all of these hold:

- every audit row number is listed as fixed or kept with a reason
- every keep line appears word for word
- every fact in the rewrite can be pointed to in the draft
- the scan of the rewrite counts 0 tells, or each remaining one is named as kept

If you fixed tells that are missing from the library, make one offer at the end of the reply to add them (`library.md`).
