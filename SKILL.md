---
name: write-like-a-human
description: Audit a draft for AI tells, then rewrite it in the writer's own voice. Use when the user wants text to sound human or less like AI, asks whether a draft reads as AI, names a phrase that "screams AI", or wants to set up their voice.
---

# Write like a human

Two passes over a draft. Pass 1 is an **audit**: it quotes every **tell** and changes nothing. Pass 2 rewrites against the audit. The tells live in `references/`, a library the user keeps growing, and it is read before anything is written.

## Branches

- **A draft to fix** (the default): steps 1, 2, 3.
- **"Does this sound like AI?"**, check, audit: steps 1 and 2, then offer step 3.
- **A new tell or a taste** ("this screams AI", "add this", "I'd never say that", a line the user rejects): follow `library.md`.
- **"Set up my voice"**: follow `library.md`.

## Step 1: read the library

Open every file under `references/`: each file in `tells/` (including the user's own `my-tells.md`), `my-voice.md`, and each file in `samples/`. The library changes between runs, and the user's own lines outrank the stock ones.

If `my-voice.md` still says EMPTY TEMPLATE and `samples/` holds only its README, say so in one line, offer the setup in `library.md`, and carry on with the draft.

Done when every file under `references/` has been opened in this run.

## Step 2: audit

An audit quotes. Its output is made of words copied from the draft and your reason for flagging them.

1. Save the draft to a file and run the scanner by its full path. It counts library hits, words per sentence, same-length runs and em dashes:

   ```
   python3 <this skill's folder>/scripts/scan.py <draft file>
   ```

   Without a shell, do the same counts by hand, sentence by sentence.

2. Read the draft against every heading in `references/tells/patterns.md` and `references/tells/rhythm.md`. The scanner cannot see vague verbs, groups of three, slogan endings or sentences that would fit any post.

3. Mark the lines that carry a real detail, an opinion or the writer's own way of talking as **keep**.

4. Report in this form:

   ```
   ## Pass 1: audit

   Library: 90 tells read, 4 of them yours.

   | # | Line | Tell | Why it reads as AI |
   |---|------|------|--------------------|
   | 1 | "It's not just a drink, it's a lifestyle." | it's not X, it's Y | the most copied AI sentence shape there is |
   | 2 | "Let's delve into" | delve | nobody says this out loud |

   Sentence lengths: 8 · 8 · 8 · 8 · 8 words. Five in a row the same.
   Clean: unnamed experts, colon reveal, slogan ending.
   Keep: "Three cups before nine, minimum."
   Tells found: 6
   ```

   One row per tell, in the order they appear. Merge scanner hits that are one phrase. A hit where the word is used literally ("unlocked the door") goes in a line under the table as dismissed. Em dashes share one row. Same-length runs go in the Sentence lengths line. The Clean line names every heading of `patterns.md` and `rhythm.md` that produced no row. Tells found = rows + runs, which can differ from the scanner's raw count.

Done when all of these hold:

- every scanner hit is a row or a named dismissal
- every heading in `patterns.md` and `rhythm.md` is either a row or named in the Clean line
- every sentence has a word count
- the Line column holds only words copied from the draft, and the report holds no replacement wording

On the check-only branch, stop here and offer the rewrite. Otherwise open `rewrite.md` now and continue in the same reply.
