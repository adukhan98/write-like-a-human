# Write like a human

A skill that gets AI to write like a person, built on the method from the reel:

1. **Two passes.** In the first pass the model is not allowed to rewrite a single word. It only checks your draft and lists every dead giveaway. Then, in the second pass, it rewrites.
2. **A reference folder it reads first.** The giveaways live in files, not in a prompt. You keep adding to them, so the check gets better every time you spot something that screams AI.

## Install

**Claude Code.** Run this, and the skill is available as `/write-like-a-human`:

```
git clone https://github.com/adukhan98/write-like-a-human ~/.claude/skills/write-like-a-human
```

**Claude (app or web).** Settings → Capabilities → Skills → upload a zip of this folder (on GitHub: Code → Download ZIP).

**ChatGPT or any other model.** Create a project, upload every file in this folder, and paste this as the project instruction: "Follow SKILL.md. Read every file in references/ before you write anything."

## Use

```
/write-like-a-human <paste your draft>
```

You get the pass 1 table (every tell, quoted, with the reason), then the rewrite, then a short list of what changed.

Other things you can say:

- "Does this sound like AI?" gives you the check only, no rewrite.
- "This screams AI: 'let that sink in'. Add it." puts the phrase into your library.
- "Set up my voice" asks you for a few things you wrote yourself, so the rewrites sound like you.

## What is in the folder

| File | What it is |
|---|---|
| `SKILL.md` | Reading the library, then pass 1: the audit |
| `rewrite.md` | Pass 2: the rewrite, opened only after the audit is done |
| `library.md` | How tells and tastes get added, and the voice setup |
| `references/tells/words.md` | Words and phrases nobody uses in real life |
| `references/tells/patterns.md` | Sentence shapes like "it's not X, it's Y" |
| `references/tells/rhythm.md` | Same-length sentences and how to fix them |
| `references/tells/my-tells.md` | **Your library.** Add a line every time you catch something |
| `references/my-voice.md` | What you do and do not want to see in your writing |
| `references/samples/` | Things you wrote yourself |
| `scripts/scan.py` | Counts the tells and the words per sentence, so the check is not a guess |

## Make it yours

The stock list catches what everyone's AI text has in common. Your own list is what makes the difference. Open `references/tells/my-tells.md` and add one line per tell:

```
- `let that sink in` (LinkedIn) mic-drop ending
```

You can run the check on its own, on any text file:

```
python3 scripts/scan.py draft.txt
```

## Credits

The stock library of tells draws on two open skills that are worth reading: [no-ai-slop](https://github.com/petergyang/no-ai-slop) by Peter Yang (MIT) and [unslop](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) from Cursor's pstack.

## License

MIT
