# AGENTS.md: working on the T.R.U.E. Code book

Instructions for any agent (or person) editing files in `book/`. Read this
first, then [`README.md`](README.md) for the contents, sync rules, and open
items.

## What this is

`book/` holds the book-length version of [`../TRUE_Code.md`](../TRUE_Code.md).
The essay is the author's original voice and the reference for everything
below. When the manuscript and the essay disagree on style, **the essay wins**.

- `manuscript/`: the chapters, in reading order.
- `examples-guide.md`: which demo file to cite for which principle.
- `README.md`: contents, conventions, sync steps, revision notes, open items.

Sources of truth that live outside `book/`: `../demo/` (code listings),
`../skill/true-code/SKILL.md` (quoted in full in Chapter 8), and `../test/`
(answer key and harness). Never edit a listing without editing its source,
and never edit a source without updating its listings.

## Working rules

1. **Preserve the essay's sentences.** Chapters 1 to 7 and 9 keep most of the
   essay's text. Expand around it. Don't paraphrase or "improve" the author's
   own lines unless the user asks. If a change to one seems necessary, propose
   it rather than making it.
2. **Keep listings verbatim.** Copy code exactly, caption it
   (`*Listing 4.1 · \`demo/go/bad/stats.go\`*`), give line ranges for excerpts,
   and renumber later listings in the chapter if you insert one. Update any
   cross-references (`Listing 4.9`, `Convert.java:12`) that move.
3. **Verify behavior claims.** If the prose says what code does with a given
   input, run it where a toolchain exists (Node, Python, and Java are
   available; Go, Rust, Kotlin, and TypeScript may not be). If it can't be run,
   reason it out carefully and say so to the user.
4. **Run the check script** in `README.md` ("Keeping the book in sync") after
   any edit. It confirms every listing matches its source and that no em
   dashes have crept into the prose.
5. **Update `README.md`** when chapters, listings, fixtures, or open items
   change: the contents table, revision notes, and open items.
6. **Label illustrations.** Anything not quoted from a real file (a sample
   report, a hypothetical snippet) must say so in the text.

## Tone and voice

The book should sound like the essay: **an experienced, modest engineer
talking to a colleague over a workbench.** Conversational, first-person,
practical, and quietly funny. Never a lecture, never a sales pitch, never a
standards document.

### Who is speaking

A working engineer with a lot of years behind them and nothing to prove. They
woodwork, garden, and farm, and they notice that the same patterns show up
everywhere. They have opinions, hold them loosely, and invite disagreement.

From the essay:

> I am but a simple engineer who has been in and around software for more
> years than I would like to admit.

> I am sure there are boards I have missed, and I would not be surprised if
> you disagree with some of my ordering or my examples. That is fine. I would
> love to hear where this holds up and where it falls apart.

Do:

- Write in first person ("I have seen this play out many times").
- Speak to the reader as "you," and to shared experience as "we" or "most of
  us" ("We have all been there").
- Draw on lived experience: pages on a Friday night, files nobody dares touch,
  the author who moved on to "bigger and brighter things."
- Defer generously to other authors and readers. The essay opens by praising
  *Clean Code* before questioning it.

Don't:

- Sound like an authority issuing rules ("Developers must...", "Always...").
- Use marketing or hype language, or claim the rubric is new, complete, or
  definitive. It is "another way of looking at it."
- Lecture or moralize. The essay nudges ("Be kind to the future readers of
  your code").

### Conversational rhythm

- **Mix long and short sentences.** A longer, explaining paragraph often ends
  on a short, plain line that lands the point:
  > None of this means testing less where it counts. Just test on purpose.
  > "It works on my machine" is an opinion.
- **Ask questions in runs** to open a topic, then answer them plainly. The
  essay's "what is good code?" paragraph is the model.
- **Use plain words.** Explain any term a mid-level developer might not know.
  Prefer "check" to "validate" in prose, "use" to "leverage," "fix" to
  "remediate."
- **Use concrete examples over abstractions.** `calculateShippingCost` versus
  `process`, `counter++` versus a comment about the vendor API.

### Humor

The humor is dry, understated, and mostly in asides. It is never the point of
a paragraph, never at the reader's expense, and never explained. If a line
needs a wink to work, cut it.

The mechanisms, with the essay's own examples:

| Mechanism | Example from the essay |
|---|---|
| Parenthetical aside that undercuts | "(and the meeting invites are multiplying)" · "Opinions change (usually right after a demo)." |
| Dry irony | "written, naturally, by someone who was also in a hurry" |
| Deadpan congratulation | "congratulations, you have a more elaborate system. More reliable, maybe not." |
| A name or object given a fate | "`temp2` is where good intentions go to become permanent." |
| Mild dread | "what else it does, with some dread" |
| Short punchline after a serious point | "Gardeners prune. It is not a character flaw." |
| Self-deprecation | "more years than I would like to admit" · "I have been paged for enough of those to spot the pattern now." |
| Turning the principle on itself | "The code has been thoroughly tested against itself." |
| Gentle callback to the reader's future | "That future reader may be you, and you may have slept since then." |

Dosage: roughly one light touch every few paragraphs, more in openings and
closings, less in the middle of a code walkthrough. A chapter with no humor
at all has drifted. A paragraph with two jokes has too many.

Avoid: puns, exclamation marks, emoji, sarcasm aimed at people or tools, pop
culture references, "lol"-style asides, and jokes that rely on knowing a
specific language community's memes.

### Analogies

Woodworking is the spine (true boards, grain, knots, cupping, rot, sapwood
and heartwood). Farming and gardening are secondary (fences, gates, tractors,
fence posts, pruning, barns).

- Keep them **physical and short**: one or two sentences, then back to code.
- Use **one analogy per point.** Don't stack them.
- **Don't force mappings.** The essay says so outright: "the four board
  defects above do not line up one-to-one with the four ideas, and I am not
  going to force them to. It is the overall picture I am after."
- Get the craft details right. If you add a woodworking or farming fact, it
  should be something a practitioner would nod at.

Established motifs, and where they were introduced. Reuse them as callbacks,
not as fresh material:

| Motif | Introduced in | Meaning |
|---|---|---|
| The true board / reading the grain | Ch. 1 | Judging code before it has aged |
| The old deck and its four bad boards | Ch. 1 | Kinds of failure over time |
| Knots | Ch. 1, Ch. 7 | Visible signs worth a closer look |
| Flower pot versus hot tub | Ch. 2 | Stakes decide rigor |
| Photo-renaming script versus moving money | Ch. 2 | Same |
| Fence too tall for the tractor | Ch. 2, Ch. 4 | Overbuilt safeguards |
| Friday night page | Ch. 1, Ch. 4 | The cost of the happy path |
| "Looks like success" | Ch. 2, Ch. 4 | Quiet, plausible failure |
| Gardeners prune | Ch. 6 | Deleting low-value tests is healthy |
| Fence post set where the auger hit soft ground | Ch. 3 | The first thing that worked |
| Barn with painted tool outlines | Ch. 5 | Understandable structure |
| Paint hides grain | Ch. 8 | Polished AI output hides the signals |

A signature line (for example "Gardeners prune," "tractor through the gate")
should appear in full at most twice in the whole book: once where it is
introduced and once as a deliberate callback.

### Claims and hedging

The essay is careful about what kind of claim it is making. Keep that.

- **Experience-based claims are hedged**: "in my experience," "I have
  learned to expect," "I would argue," "I suspect." Don't overdo it: about one
  hedge per section, not one per sentence.
- **Facts about code are stated plainly**: "In Go, floating-point division by
  zero doesn't panic. It produces `NaN`." No hedge, and verified (rule 3).
- **Illustrative numbers carry "say,"**: "A team that spends, say, three weeks
  debating..." · "A suite that takes, say, an hour to run..."
- **Never overclaim.** A clean review "doesn't guarantee a true board."
  The good examples were not perfect the first time, and the book says so.

### Balance

Every principle has a ditch on both sides of the road. Each principle chapter
includes a "How to take it too far" section, and new material should keep the
same balance: too little care is a flaw, and so is too much. Stakes decide
rigor. If you add a recommendation, consider whether it needs its "but don't
overdo it" counterpart.

## Mechanics

### Punctuation

- **No em dashes** in prose. Use commas, colons, parentheses, or a new
  sentence. (The check script enforces this.)
- **No semicolons** in prose. The essay has none. Split the sentence instead.
- **No exclamation marks.**
- **Parentheses** for asides and humor. **Colons** to introduce a list or a
  payoff.
- Quotation marks around coined or ironic phrases: "good," "true," "works on
  my machine."

### Contractions

The essay prefers uncontracted forms by about three to one ("It is," "do
not," "I am"), with contractions where the sentence is closest to speech
("doesn't," "can't," "it's"). Default to the uncontracted form, and use a
contraction when the uncontracted one would sound stiff out loud. Later
chapters have drifted toward contractions (see "Known drift" below).

### Words and openers to avoid

- Filler and inflated vocabulary: "delve," "leverage," "robust," "seamless,"
  "crucial," "vital," "landscape," "ecosystem," "game-changer," "unlock,"
  "empower," "it's worth noting that," "in today's fast-paced world."
- Repeated sentence openers. Watch "That's...", "Notice...", "Here is...",
  and "This is..." at the start of paragraphs. The essay uses each rarely.
- "Simply," "just," "obviously," and "of course" when they imply the reader
  should already know.

### Formatting

- Each principle chapter opens with the essay's block-quote epigraph and a
  bold line, "**The question it owns:**".
- Headings are short and plain, often a phrase from the text ("The failure
  that looks like success"), sentence case.
- Bulleted lists use a **bold lead-in** when items are parallel ideas, and
  plain bullets for short checklists.
- Tables are for comparisons (bad versus good, lens versus question). Don't
  use a table where two sentences would do.
- Each principle chapter ends with "## Questions to carry", a short bullet
  list of questions in the reader's own voice.
- Inline code for identifiers, values, and file paths. Italics for the
  occasional stressed word (*why*, *do*), sparingly.

## Chapter pattern

Principle chapters (3 to 6) follow this shape. New chapters on a similar
footing should too:

1. Epigraph and "The question it owns."
2. The essay's framing, expanded with one or two fresh anecdotes or analogies.
3. "Same task, two ways": the lead bad/good pair from `examples-guide.md` §4,
   bad first, then good, with a plain walkthrough of each.
4. Supporting examples, shorter.
5. "How to take it too far."
6. "Questions to carry."

When walking through code: say what it does with a normal input, then ask a
"what if?", then show what goes wrong in concrete terms (the actual return
value, who would notice, what it would cost). Prefer the reader's
consequences ("a store with no orders this week now looks like...") over
abstract terms ("this violates the contract").

## Quick before and after

Flat (avoid):

> It is crucial to validate inputs at boundaries to ensure robust error
> handling and prevent unexpected behavior.

In voice:

> Check what comes in at the edges. A negative price is a bug somewhere
> upstream, and a function that quietly turns it into a free item is helping
> that bug hide.

Flat (avoid):

> Overly comprehensive test suites can negatively impact developer
> productivity.

In voice:

> A suite that takes, say, an hour to run is, in my experience, a suite
> people stop running.

## Known drift in the current draft

Found while writing this guide. Fix these in the editing pass, then delete
the entries as they are done.

- **Contractions** rise steadily from Chapter 4 onward and are heaviest in
  Chapter 8 (roughly 64 contracted to 10 uncontracted, against the essay's
  roughly 1 to 3). Move these back toward the essay's balance.
- **"That's" as a sentence opener** appears about 20 times in Chapters 4 to 8
  and the appendices. The essay never uses it. Vary these.
- **Semicolons in prose**: Chapter 4 ("don't pretend; tell the caller" and
  "The comment wasn't stale; it was true in the author's head") and
  Appendix B ("rejects empty input; the bad one silently returns `0`").
- **Humor is thinner** in Chapters 4 to 8 and the appendices than in the
  essay. Each could use one or two light touches of the kinds listed above,
  especially in openings and closings.
- **"Paint" motif** is used six times in Chapter 8. Keep the introduction and
  one callback, and let the rest go.
- **Signature lines reused**: "Gardeners prune" (Chapters 6 and 8) and the
  tractor-and-gate line (Chapters 2 and 4). Each now sits at the two-use
  limit. Don't add a third.
- **Phrases that read as the editor, not the author**: "my favorite"
  (Chapter 6), "I want to be careful" (Chapter 3, Appendix B). Check whether these sound like the essay's
  speaker, and rephrase if not.
