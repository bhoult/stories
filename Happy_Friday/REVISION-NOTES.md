# Revision notes — branch `trust-the-reader`

**Uncommitted, for review. 31 chapter files changed. 138,494 → 139,983 words.**

This branch has two halves and they pull in opposite directions:

| | |
|---|---|
| **Subtraction** — 137 cuts of explanatory narration | **−3,549 words** |
| **Voice pass** — 14 changes from `characters.md` | ~neutral |
| **Addition** — new scenes, all dramatised | **+5,000 words** |
| **Net** | **+1,489** |

**The book is now slightly longer than when the cutting started.** Every addition is scene or dialogue rather than exegesis, so it doesn't reintroduce the problem — but the original diagnosis was *a novel of ideas that explains its ideas*, and more pages is not the cure. **Anything after this should be subtraction.**

---

## Read this in three passes, not one

**Pass 1 — the five things that are genuinely new.** Read these as prose, not as diff. About 45 minutes.

| Where | What | Words |
|---|---|---|
| **Ch7** | Rebuilt from a 699-word stub into the Act One curtain | ~2,100 |
| **Ch20 / Ch21 / Ch27 / Ch33** | **The radio woman** — the thread that serves nothing | ~1,900 |
| **Ch31** | **The physical.** Moss, the balance scale, 165 | ~970 |
| **Ch31 + Ch34** | **The rooster.** Maria says it; Jim buys five days | ~750 |
| **Ch14** | Journal #9 rewritten — 508 → 204 words | — |

**Pass 2 — the cuts.** `git diff --word-diff=color main -- Happy_Friday/chapter_NN.md`, chapter by chapter. Use word-diff; a one-sentence cut inside a paragraph otherwise shows as a whole changed paragraph. The appendix at the end of this file says what now carries each thing that came out.

**Pass 3 — the voice pass.** 14 changes listed in their own section below. Small, and mostly in dialogue.

**Chapters you can skip entirely:** 4, 10, 11, 16, 17, 23, 24, 25, 26, 29, 32, 33*, 35, and both interstitials. *(Ch33 has one short insertion.)*

---

---

## The rule I applied

Your test: **can the reader still get it from context?** For every candidate the question was whether the scene had already delivered the thing the paragraph was about to explain.

- **Cut** when the concrete detail did the work and the paragraph converts it into a statement.
- **Keep** when the reader genuinely cannot infer it — mechanism, chronology, anything factual, or the first statement of a real idea.
- **Rework as scene or dialogue** when it's needed but narration is the wrong vehicle.

Nothing was cut on grounds of taste. Several passages I'd personally trim are still there because they were doing work.

---

## The reworks — read these first

Six places where I put the information somewhere else instead of deleting it. These are the ones most likely to need your judgment, because they change what's on the page rather than removing it.

**Ch2 — Pembrook's bathrobe.** A paragraph explaining that he'd never have stood outside exposed became a memory of him knocking on the door at nine in the morning to complain that a man down the row was mowing without a shirt on and there were *children* in this park. Then: *"The part of him that knew the difference was gone."*

**Ch8 — Jim's coffee test.** Three paragraphs of Nate explaining someone else's method became Nate deducing it *at* Jim across a folding table, and Jim topping him: *"Son, I've been shaking hands with strangers at a church door for thirty years."*

**Ch8 — Maria's pantry.** The paragraph analysing her shelf logic went, because she explains the system out loud in the dialogue directly above it. Replaced with: *"She had been here four days and she had already built the leaving into the shelves."*

**Ch18 — Marcus, after the hospital lot.** *"He walked beside me and said nothing, which was the right thing"* became Marcus saying one thing, at a mile, without turning his head — that he keeps two versions of Ava and has to feed both every morning or one wins, and Nate's just got decided, and he won't say that's better.

**Ch29 — Moss on rooting.** She was repeating, nearly verbatim, the neurons-and-dendrites reading **Nate already made himself on the hilltop in Ch28.** She now says so and adds what he didn't have: the emitter jams a wireless system, and what he's looking at is a cable.

**Ch30 — survivorship bias.** The book's sharpest self-indictment was being thought silently in front of the one person qualified to answer it. Moss now draws it out — *"Go on and say the rest of it"* — refuses to console him, and ends on something new: *"It is also the only kind there has ever been."*

---

## Four structural changes

**Journal #15 splits at the seam (Ch22).** The entry written the night after the roadblock was the longest and most articulate in the book, by a boy who could not form words that afternoon. It's now four lines, two unfinished, then a marked break, then the eleven-movement version dated Day 44. Nothing is lost. **This is the change I'm least certain of** — check whether the marked seam is too clever.

**Journal #1 roughened (Ch5).** Written hypothermic and feverish at 3am on Day 3, and it contained a formed HPA-axis thesis. Now it reaches instead of concluding, and ends on two lines standing alone: *"My hand is bad. / I need Mom."*

**One cruelty left unforgiven (Ch20).** The tree-stand kill: *"It felt good. I was going to put down that it also felt terrible, and then I noticed that I put that part in every single time, and I have started wondering who exactly I am putting it in for."* Cuts the absolution and indicts the habit of absolving.

**One thing he is certain of at the end, and wrong about (Ch34).** Ruth asks what he thinks is still in them, and he says nothing, six weeks of watching behind it — **"the only thing in this notebook I have never once had to revise."** The reader has been inside one. Nothing corrects it afterward. In a book whose thesis is that survival is revision, the unrevised belief is the false one.

Plus **§10.1 (epilogue)**: one paragraph making the eleven-hour stall a temperature rather than a deliberation, which protects Moss's termite-mound speech.

---

## What I did *not* do

New writing and plot decisions, not revision:

| # | Item |
|---|---|
| §8.3 | Phil returns and wins the argument |
| §8.4 | Break the group over Maria's arithmetic |
| §8.5 | Kill a decent person badly, on the page |
| §8.8 | An image for eight billion, in Act One |
| §8.10 | Put something in that doesn't belong |

**Chapters untouched:** 23, 25, 26, 32, 33, and both interstitials. Ch23/25/26 are recent and already tight; Ch32 is the best chapter in the book; the interstitials and the epilogue are the mode everything else is being moved toward.

**Still available:** maybe another 1,500–2,000 words of the same kind, but it gets genuinely subjective past here. I stopped where the scene unambiguously already delivered the meaning.

---

## Second sweep — ch13, 14, 15, 19, 21, 28, 31

The first pass was thorough through ch8 and got coarser as the batches widened. Measured by changes per thousand words, eight mid-book chapters had been skimmed — **ch14 is 5,668 words and had exactly one change.** These 25 are that gap closed. Three kinds of thing turned up that the earlier passes had not:

**The order of march (ch28) — the largest single cut in the branch, 67 words.** A full roster re-explaining every character's coping mechanism at the top of the herd crossing: Jim's calm and his faith, Marcus's depression as dominant strategy, Dale's recovery skills, Maria's six years, Ruth's empty bloodstream. The reader has known five of those for twenty chapters. Kept the two that are *not* derivable — Maria's dread and Ruth having nothing in her — and let the rest go to bare names. It reads faster and the two that remain now land: *"Then Marcus with Caleb on his back. Then Dale. Then Maria, because six years of living with an addict…"*

**A duplicated image, ch14 and ch15.** The organism hunting by chemical signature is compared to a shark smelling blood in both chapters. Neither needed it — each follows a better line. Ch15 now ends on *"Crying is fear made audible."* Ch14 on *"You can't smell fear through a septic tank."*

**A repeat inside one chapter.** Ch14 paragraph three: *"invulnerable is the most dangerous feeling in the world."* Ch14 journal entry #4: *"knowing what you're doing is the most dangerous feeling in the world."* The journal now goes somewhere else: *"The world does not care what you know. The world did not even look up."*

### One cut Charlene caused

Ch21, at the end of the passage where Nate admits the anger wanted a target: **"I would not yet know the cost."**

That was doing real work when it was written. It is now a promissory note two chapters ahead of `chapter_22b`, where Charlene delivers the cost at 3,600 words from inside it. The line tells the reader to expect what the book is about to inflict on them. Cut — this is the clearest case in the branch of new material making old signposting redundant, and worth checking whether anything else near the roadblock now over-prepares.

**Also worth your eye:** ch13's *"I don't narrate all of them because some things lose their meaning when you pin them down with words"* — a sentence about declining to narrate the ordinary hours, standing where the ordinary hours would go, directly after a paragraph of grape juice and Dale carving a pill bottle that already is them. The paragraph now starts *"We passed hours like that sometimes. More often than the fear, if I'm honest."*

### Still not swept

Ch16 (6,320 words, 5 changes), ch18 (7,663, 8) and ch20 (7,525, 5) are the biggest remaining. I read both passes over them and think they're closer to clean than ch14 was, but I would not swear to it at the density I gave ch2. Say the word and I'll do them at the same resolution as this sweep.

---

## Voice pass — 14 changes

A separate pass from the trust-the-reader cuts, made from `characters.md`. **Read them together:** the character file explains why each line changed, this diff shows the line.

Scanning every character's dialogue against their register card, **Marcus, Maria, Dale, Jim and Ruth came back clean.** Several apparent violations were Nate's *unattributed* lines sitting next to theirs — Ch13's *"a new vector"*, Ch17's *"directed, aggressive, food-motivated"*, Ch23's *"hepatic clearance"* and Ch32's *"a cardiac event is a catecholamine event"* are all his.

The real gap was the inverse of the obvious one: **nobody had verbal tics.** Everyone spoke complete, grammatical, unaccented English. Charlene stumbles and loops, which is why she reads as a person. These changes give the others habits of their own:

- **`ch20`** — SIENNA: taxonomy in antithesis — Nate's formula. She reports what a body does, she does not classify
- **`ch20`** — SIENNA: no I, no contraction, 'population center' — sat at Maria's end of the table
- **`ch17`** — RUTH: 'what exactly can we do' is an appeal. Ruth does verdict, then stops. Also un-contracts her — she does not contract when she is being precise
- **`ch08`** — SIENNA: 'not coordinated' is Nate's word; she describes spacing, and 'though' is seventeen
- **`ch18`** — MARCUS: drops the subject ('Creates three problems'), and 'completing the analysis' was Nate's label on him; 'physical difficulty:' is a heading, not speech
- **`ch19`** — MARCUS: fronted participle is how he talks; 'that's hiking, that's the whole thing' was a summary — 'the whole job' is his frame for everything
- **`ch18`** — MARIA: leads with the number and answers a question nobody has finished asking; drops 'we need/we can't' hedging
- **`ch18`** — DALE: stacks a second and third question onto the first, and says 'a person' where he means himself — the recovery-room habit of speaking about yourself at one remove
- **`ch08`** — RUTH: says the name first when she is about to correct someone — the thirty-nine-year classroom habit
- **`ch06`** — SIENNA: 'the activation, the adrenaline, the physical intensity' is Nate's triadic list and 'my strengths are all liabilities' is his abstraction; the great closing line needed neither, and she is seventeen
- **`ch28`** — MARCUS: drops the article, and converts distance to time — twenty years of being paid by the hour and not by the mile
- **`ch18`** — MARCUS: 'do all right' and 'reckon' — the only two regional markers he gets in the book, both in one line, both syntax rather than spelling
- **`ch12`** — JIM: pastoral register — he stops the person, waits for the eyes, un-contracts as he goes formal, and shifts 'scared people' to 'a scared man' because he is talking about one man he knows
- **`ch19`** — FIXUP of my own edit: 'the whole job' collided with Jim's dying line in ch32; 'the whole trip' is Marcus's frame anyway

**Two deliberate non-changes:** Maria's *"What are they becoming?"* (Ch28) is her only question in the book and should stay. Ruth's *"Nate,"* plus a towel over the hens (Ch23) is already the joke working.


---

## The new scenes — full list

Everything written after the cutting stopped. **This is what you have not read before.**

### Ch7 "The Pattern" — 699 → 2,137 words
The Act One closer was a 699-word transit scene. It now earns its title: the crossing is an experiment, Sienna makes him state the bet, and the blood pressure cuff becomes the argument — *"That's not a before. That's just you measuring how much it costs to measure."* The Carhartt man gets the truth rather than the flattering version: he doesn't stay calm, he becomes unable to do anything at all and his body keeps walking. And Jim's sign lands as the curtain — the thesis of the novel on cardboard, written by somebody else, days earlier, which Nate had logged as *occupied, low activity.*

### The radio woman — Ch20, Ch21, Ch27, Ch33
A voice on a CB at eight-forty, reading obituaries she wrote that day for people from a town she never names. **She has no information, never identifies herself, and never addresses a listener.** Nate is compiling a record of how people died; she is compiling one of how they lived, and the book never says so.
- **Ch20, night eight** — first encounter. Gerald Pruitt, Vera Lindenmuth, and Kaylee Bratcher, nineteen, on whom her composure fails.
- **Ch21** — the night between the wolf-knife proposal and the wire. She breaks her own rule and reads about a stranger at a bus stop. Sienna's only response: *"Eight hours."*
- **Ch27** — four nights after the roadblock. Alton Frye and the bookmobile.
- **Ch33** — *"I do not know when she stopped."* The one thing he never recorded.

### Ch31 — the physical
Moss corners him with a clipboard on the fifth day of asking. A balance scale. **165.** The number isn't the point; the point is that *"I'm a hundred and ninety-five pounds, I can't run"* has been his move since Day 4 and is no longer true. Moss refuses to make it good news and gives him the resting pulse instead — 66, against the 118 he recorded crossing the trailer park on Day 5.

### Ch31 + Ch34 — the rooster
The one place the group's arithmetic is put against its decency. Maria says it at the table; Marcus won't defend his own coop because it doesn't work; **Nate has no standing to object and says nothing.** Jim ends it with *"Not this week."* He had five days. In Ch34 the rooster is gone, Maria told Caleb herself, and Caleb has not named anything since.

### Ch14 — journal #9
508 → 204 words. He starts the numbered list, gets two down, writes *(3)*, and stops: *"My hand won't do the numbers tonight."*

---

## Physical continuity fixes

Separate audit, five real errors:

- **Nobody had boots.** Sixty miles of Ozark trail in canvas donation sneakers, in the sequence built on foot discipline. Atwoods is a farm store; the boot wall is now in the haul — **and only five of eight get a fit.** Sienna's feet are a women's eleven and she walks it in the sneakers.
- **Nate is 195 lbs, not 180** (BMI 28.8, ~96th percentile; 5'9", an inch taller than Sienna). Changed in eight chapters.
- **Ch20's "maybe five pounds, maybe eight"** contradicted the 195→165 arc. He now guesses, low, without a scale.
- **"Packs that weighed more than Caleb did"** — heaviest pack is 32 lbs; a seven-year-old is about fifty.
- **Jim carries 20 lbs against Maria's 15-lb allocation** — now named rather than left as a slip.

---

## Every change, by file

Each entry says what now carries the thing that came out. **−n** = words removed.

### `chapter_01.md` — 5 changes, +129 words

- −25 — the four sentences before it already are the framework
- −32 — the vote count is the fact; the three-clause gloss is the coloring-book paragraph early
- −24 — the list above is the evidence; one sentence of verdict is enough
- −8 — tightened; keeps the point that his body knows before he does
- −40 — the order is the joke; the paragraph explains the joke while telling it

### `chapter_02.md` — 11 changes, +370 words

- −36 — restates 'without knowing I was cataloguing it'; fog-of-war is tripled by Ch3
- −53 — keeps the joke, drops the lecture about what people imagine
- −58 — the drink-and-return sequence delivered all of it; keeps the adaptation-speed fact
- −29 — 'tether' restates the sentence before it
- −37 — the made bed is the whole paragraph; ends the section harder
- −20 — the coinage is dramatized in the paragraph above
- −28 — the simile was explaining itself while it ran
- **REWORKED** — REWORKED AS SCENE: a specific memory of the man doing the opposite carries it
- −33 — Ch3 makes this argument again and better ('Waited for us')
- −28 — 'a home instead of a metal box' explains what the mug and the glasses are doing
- −17 — 'replacement' then a sentence defining replacement then three alternatives for it

### `chapter_03.md` — 9 changes, +271 words

- −38 — the calculation is in the paragraph above; keeps the image Ch25 calls back to
- −31 — the next paragraph does the mechanism; this one only names it
- −39 — conclusions paragraph following a conclusions paragraph; keeps the inference
- −38 — five words carry the method; the setup is scaffolding
- −3 — the Ricky Sims scene just showed all four; the box is the character
- −58 — keeps both data points and the conclusion; drops the working
- −24 — the paragraph above is the exhibit list; the museum is the whole idea
- −4 — 'predator approaching a food source' then 'purposeful, acquisitive' — same note twice
- −36 — keeps the false premise, drops the restatement of it

### `chapter_04.md` — 5 changes, +120 words

- −13 — the reward-pathway sentence is a lecture inside an already-explained image
- −28 — three sentences of the same fact; the third is the one
- −25 — the seed sentence restates the installments sentence
- −14 — the list appears verbatim two paragraphs above
- −40 — the sentence before it already says it was for her husband

### `chapter_05.md` — 4 changes, +62 words

- −28 — roughened: written hypothermic and feverish at 3am; the certainty becomes a reach, and the last two lines stand alone
- −4 — 'the variable wasn't location' — the Jim example just established that
- −17 — the first two sentences summarise the preceding four pages
- −13 — the next four paragraphs are the full argument; this pre-empts them

### `chapter_06.md` — 5 changes, +224 words

- −48 — keeps the move and the verdict, drops the paragraph explaining the move
- −33 — the exchange above IS the broken pieces fitting; naming it flattens it
- −27 — the prisoner's dilemma was explained in full one chapter ago
- −74 — she says all of it herself two paragraphs later — 'the gun fires and you go'
- −42 — her account of the interchange delivered every clause of it

### `chapter_07.md` — 2 changes, +47 words

- −25 — 'placed to be visible from the road' + 'lighthouse' both gloss the same cardboard
- −22 — 'eating and drinking with purpose' has been established for three chapters

### `chapter_08.md` — 6 changes, +255 words

- −64 — six sentences to say what the image already says
- −28 — the scene is the argument; the last sentence explains the scene
- **REWORKED** — CONVERTED: three paragraphs of Nate explaining Jim's method -> Nate deducing it at Jim, and Jim topping him
- −54 — Jim's own 'turns out it might be operational advice' does the whole paragraph
- −83 — she explained the system out loud in the dialogue directly above
- −13 — the hedge is throat-clearing before a good clause

### `chapter_09.md` — 5 changes, +179 words

- −17 — the middle sentence is the last sentence, spelled out
- −32 — the loop itself is the evidence; three sentences of setup before the line
- −62 — and then Jim says 'I suppose that changes the sermon,' which is the whole paragraph
- −29 — Marcus's speech above is four hundred words of exactly this, with pictures
- −39 — he says the food/medication math out loud to Jim in the next paragraph

### `chapter_10.md` — 4 changes, +129 words

- −38 — Ruth's own 'you thought I was an old woman with a pill bottle' already did it
- −24 — the three sentences above show exactly what it was pulling and where
- −49 — Jim states the accusation in full one line earlier
- −18 — trimmed

### `chapter_11.md` — 5 changes, +129 words

- −19 — Ruth's Carroll quote sets it up; the middle three sentences unpack a metaphor twice
- −34 — keeps the distinction, drops the inventory
- −27 — journal #6, four paragraphs above: 'pay attention. Revise. Don't get attached to being right.'
- −32 — the last sentence explains a habit the whole chapter has been showing
- −17 — the second sentence explains the simile in the first

### `chapter_12.md` — 4 changes, +232 words

- −111 — journal #7 says the vanity part four pages later, better
- −70 — Sienna says this to his face in Ch14 and again in Ch18; the narration version pre-empts both
- −24 — the shoe carries it; the property-and-territory clause explains an image that just ran
- −27 — the adjective list and the verb list say the same thing back to back

### `chapter_13.md` — 8 changes, +178 words

- −45 — the Jim comparison lands it; the next four sentences unpack the comparison
- −27 — 'different roads to the same quiet place' is already Ch9's line about Marcus
- −37 — throat-clearing in front of a joke that works cold
- −22 — said here, then said again, then said a third time by Marcus in dialogue on the next page
- −10 — a gloss on two words of dialogue that were already the gloss
- −7 — the colon clause defines the aphorism in front of it
- −30 — a paragraph about not narrating things, in place of narrating them; the grape juice above is the demonstration
- +0 — FIXUP of my own cut: 'shelves' and 'dusty' were both already used in the same paragraph

### `chapter_14.md` — 10 changes, +162 words

- −16 — the last sentence restates the three before it
- −27 — DUPLICATE IMAGE: shark-and-blood again; the septic-tank line already is the point
- −4 — an aphorism announcing the demonstration that follows it in the same paragraph
- −14 — 'smart became informed became prepared became invulnerable' already named it one paragraph up
- −25 — three sentences of setup for a sentence that needed none
- −20 — three labels for the thing, then the line that says it
- −16 — no strategy / not aimed / just force / raw collective force — four times
- −13 — the sentence after says it better and immediately
- −16 — the two questions Marcus just asked are the demonstration
- −11 — INTERNAL REPEAT: 'the most dangerous feeling in the world' is used verbatim in the chapter's third paragraph

### `chapter_15.md` — 3 changes, +69 words

- −15 — cuts Nate awarding himself equal credit for staying in the steeple
- −43 — the one word is the whole reaction; the sentence after unpacks a word that needs nothing
- −11 — DUPLICATE IMAGE: the same shark-and-blood simile runs in ch14; this one follows the better line

### `chapter_16.md` — 5 changes, +196 words

- −18 — three sentences of throat-clearing before the best sequence in the act
- −53 — restates the siege-engine paragraph directly above it
- −26 — the count table at the top of the chapter is the argument
- −71 — the preceding page shows every step of the loop happening
- −28 — the question is asked twice in two forms

### `chapter_17.md` — 2 changes, +64 words

- −47 — Maria's speech above lists every input and output; Nate repeated her list back
- −17 — the flat voice is the evidence; 'Dale's version of bravery' is the grade

### `chapter_18.md` — 7 changes, +54 words

- −50 — the mechanism has been established for fifteen chapters; the clock detail does more
- −10 — the last clause explains the three words before it
- −58 — the accelerant line four paragraphs down says all of it, once
- +5 — 5:52 is the interstitial's clock-in — Nate can't know it; 5:45 is his
- **REWORKED** — CONVERTED: 'said nothing, which was the right thing' -> Marcus given the not-knowing theme from the other side
- −23 — Marcus lays out the whole plan in the dialogue directly above
- −30 — we have watched her do this for ten chapters

### `chapter_19.md` — 5 changes, +128 words

- −14 — the two corrections were just demonstrated in detail
- −48 — the doubled 'it had to be earned' and the restated conclusion
- −21 — three fragments spelling out a parallel the sentence already made
- −29 — three clauses instructing the reader in what a walking stick is for
- −16 — telling the reader the moment matters, in front of a paragraph that does it

### `chapter_20.md` — 5 changes, +169 words

- −63 — Dale says it in five words on the next line
- −18 — §8.6 — cuts the absolution and indicts the habit of absolving
- −24 — the paragraph above lists the water, the hand, the split-time talk — that IS her trying
- −50 — the paragraph above already inventories everything she watched me do
- −14 — 'a matched set' plus the gloss on the matched set

### `chapter_21.md` — 3 changes, +47 words

- −2 — three categories of reading where one clause and a joke do more
- −38 — the barriers and the wire and the abandoned Humvees have already said 'checkpoint'
- −7 — CH22B MAKES THIS OBSOLETE: a promissory note about the cost, two chapters before Charlene delivers the cost herself

### `chapter_22.md` — 4 changes, -10 words

- +140 — the entry a boy who could not speak that afternoon wrote, and the one he wrote three weeks later, marked
- −38 — the paragraph promised a full entry; the entry now fails
- −54 — eleven words say the whole preceding sentence
- −38 — 'complete and permanent' + 'would never' + 'never talk about it' + 'buried' — four times

### `chapter_24.md` — 1 changes, +7 words

- −7 — 'temporal, irreversible' is the label on the two images that follow it

### `chapter_27.md` — 3 changes, +87 words

- −47 — Ch13's grape-juice paragraph already made this argument in full
- −26 — Jim says 'that's also what faith is' and Dale agrees; the narration says it a third time
- −14 — 'managing the addict' vs 'walking with the man' labels what the pace already shows

### `chapter_28.md` — 8 changes, +294 words

- −25 — turns a summary into the failure it actually was; keeps the line
- −66 — the mechanism is genuinely new and stays; the four sentences describing the babble are the babble
- −32 — four ways of saying wired, then the line that says it
- −67 — a roster re-explaining coping mechanisms the reader has known for twenty chapters; keeps the two placements that are not derivable (Maria's six years, Ruth's empty bloodstream)
- −32 — 'like communion' is the whole sentence; the rest describes a valley we have just been shown
- −8 — 'close enough to activate recognition, too far to complete' then the same idea again at length
- −19 — parsing an expression into its three components; the glance is the beat
- −45 — dissipated / dampened / dissolved / jammed — four verbs for one event, ahead of the image that lands it

### `chapter_29.md` — 1 changes, +42 words

- −42 — Nate worked out neurons-and-dendrites himself in Ch28; she should confirm and add, not repeat

### `chapter_30.md` — 2 changes, -48 words

- **REWORKED** — CONVERTED: the book's best self-indictment, currently thought silently at the one person qualified to answer it
- −18 — the inventory of what hadn't changed, in a sentence about what had

### `chapter_31.md` — 2 changes, +68 words

- −38 — two figures for one idea; the engine block is concrete and the second is the better close
- −30 — three sentences describing shallow sleep before the good paragraph that follows

### `chapter_34.md` — 2 changes, -50 words

- −4 — Ch27 already has 'the practice was the same, the names were different'
- +54 — §8.9 — the reader has been inside one; and in a book about revision, the unrevised belief is the false one

### `chapter_35_epilogue.md` — 1 changes, -55 words

- +55 — §10.1 — protects Moss's termite mound; the stall is temperature, not thought
---

## Reverting

Each change is a single contiguous replacement. To restore a whole file:

```bash
git checkout main -- Happy_Friday/chapter_NN.md
```

For individual ones, tell me which and I'll put them back.
