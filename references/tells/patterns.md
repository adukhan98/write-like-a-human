# Sentence patterns that give AI away

Words are the easy part. These shapes survive after every "delve" is gone, and readers feel them even when they cannot name them. The lines that start with `re:` inside backticks are patterns the scanner searches for. The rest you check by reading.

## It's not X, it's Y

The most copied AI sentence there is. It invents something nobody claimed, knocks it down, and presents the real point as a reveal.

> It's not just a drink, it's a lifestyle.
> The question isn't the model. It's the eval.

Fix: say Y. "The eval matters more than the model." If X was a real belief worth answering, say who holds it.

- `re:\b(?:is|are|it's|that's|this is)(?:n't| not) (?:just |only |merely |simply |about )?[^.!?\n]{1,60}?(?:[,.;:]| [—–-]+) ?(?:it's|it is|they're|that's|this is|but)\b`
- `re:\bnot (?:just|only|merely) [^.!?\n]{1,60}?\bbut\b`
- `re:\bless about [^.!?\n]{1,50}?\bmore about\b`

Its cousin is the negative list: "Not a tool. Not a trick. A system." Say the last part only.

## Groups of three

AI reaches for three adjectives, three benefits, three short clauses, because three sounds finished. One triple in a piece is fine. Three triples is a machine. Keep the item that is true and specific, drop the two that are there for the rhythm. When you cannot tell which one is true, keep the plainest and ask the writer.

> fast, simple, and powerful

## The colon reveal

A short setup, a colon, then a dramatic payoff.

> The best part: it learns.
> The result? Total clarity.

Fix: write it as one plain sentence. Colons are for lists and examples. The question-then-answer version is the same trick.

- `re:\b(?:the (?:best|worst|hard|real|key|only|funny|scary) (?:part|thing|truth|problem|secret|lesson)|the result|the catch|the twist)\s?[:?]`

## The trailing "-ing" comment

A fact, a comma, then an "-ing" phrase that pretends to explain what the fact means.

> The update adds search, highlighting the team's commitment to users.

Fix: delete the tail, or replace it with what actually happens next ("so you can find old drafts").

- `re:,\s(?:highlighting|underscoring|showcasing|reflecting|emphasizing|emphasising|ensuring|demonstrating|signaling|signalling)\b`

## Nobody is doing anything

Things happen on their own: "decisions were made", "the strategy emerged", "the tool empowers teams". Real writing has a person who did something. Put the person back and use the verb for what they did.

## Vague verbs

Verbs that say something good happened without saying what: unlock, drive, enhance, boost, optimise, enable, transform, improve. Ask "what did it actually do?" and write that. If the draft does not say, that is a missing fact to ask the user for, not something to make up.

> They help me unlock incredible focus. → I get two hours of work done before anyone messages me.

## Unnamed experts

"Experts agree", "studies show", "many believe", "it's widely known". Name the source or cut the claim.

- `re:\b(?:experts|studies|research|many people|critics|observers) (?:agree|show|shows|suggest|suggests|say|believe|argue)\b`

## The sentence that fits anywhere

Take a sentence out and ask whether it could go unchanged into a post about a different person, product or city. "Consistency is the key to long-term success" fits everywhere, so it says nothing here. Cut it or replace it with the detail only this piece has.

## Telling the reader how to feel

"This is important." "Here's why that matters." "Let that sink in." "Read that again." If the fact is striking, it works without the sign. If it is not, the sign will not help.

- `re:\b(?:let that sink in|read that again|think about that|here's why (?:that|this|it) matters)\b`

## The slogan ending

The last line zooms out into a tidy saying, often another "not X, it's Y".

> Because in the end, coffee isn't a habit. It's a ritual.

Fix: delete it and end on the last concrete sentence. Do not write a better slogan. The same goes for a closing paragraph that repeats what the piece just said ("In conclusion", "Ultimately", "Overall").

## The same word in three costumes

"The tool… the platform… the solution…" for one thing. People repeat the plain word. Pick one name and keep it.

## Punctuation and layout

- Em dashes as the default way to join two thoughts. One in a long piece is fine. Several in a short one is a signature. The scanner counts them.
- Bold scattered through sentences for emphasis.
- Emoji at the start of every line or heading.
- Bullet points where two sentences would read better.
- Title Case In Every Heading.
- A header over two sentences of text.
