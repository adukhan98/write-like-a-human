# The library

The library is what makes this repeatable: every tell the user catches once is checked for on every later run.

## Add a tell

When the user points at something that sounds like AI, or rejects a line in a rewrite, append one line to `references/tells/my-tells.md` under "Phrases":

```
- `let that sink in` (2026-01-14, LinkedIn post) mic-drop ending
```

The backticks hold the shortest phrase that identifies the tell, since that is what the scanner matches, ignoring capitals. The bracket holds today's date and the source if the user gave one. A shape that no fixed phrase captures becomes a regular expression inside the backticks, starting with `re:`, if you can write one that matches the user's example and leaves a normal sentence alone. Otherwise describe it as a sentence under "Patterns in plain words", for the audit's reading pass.

Where the environment gives you no way to write the file, print the line for the user to paste in.

Done when the line is in the file (or printed), and running the scanner on the user's example flags it.

## Add a taste

"I like how this sounds" goes under "Things I want to see" in `references/my-voice.md`. "I'd never say that" goes under "Things I never want to see". Writing that is truly the user's own gets saved as a file in `references/samples/`, on their yes.

## Set up the voice

1. Ask for two or three things the user wrote with no AI involved: old posts, emails, messages. Save each as a file in `references/samples/`.
2. Ask who reads their writing and where it is published.
3. Ask which words or habits they already hate in AI text. Each one becomes a line in `my-tells.md`.
4. Fill in every section of `references/my-voice.md` from the samples and answers, in the user's own words where they gave them, and remove the EMPTY TEMPLATE line.

Done when `my-voice.md` has every section filled, the user has seen it and corrected it, and `samples/` holds their files.
