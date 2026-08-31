# Happy Friday — Style Guide

Rules derived from actual editing on this manuscript, mostly by finding the same fault repeatedly. **Every rule here was earned by getting it wrong first.** Kept so the reasoning survives between sessions.

Companion files: `characters.md` (voice, register, continuity locks), `critique.md` (structural diagnosis), `REVISION-NOTES.md` (what changed and why).

---

## 0. The one rule underneath all the others

**The book's habit is to finish a true sentence and then add one more clause telling the reader how to feel about it.** That last clause is almost always the one to lose.

It appears in at least five disguises. Learn to see the shape rather than the wording, because it has no fixed wording and greps will not find it.

---

## 1. The five disguises

### 1.1 The antithesis flip
Concrete detail pivoted into portable wisdom.

> ~~"a dull blade tears the grass and a sharp one cuts it, and the grass knows the difference even if you don't"~~
> ~~"She did not say good. She said, again."~~

**Test:** could this sentence be printed on a mug? Then it is doing the writer's satisfaction, not the scene's work.
**Note:** this is the default reach of anyone trying to make a line land. It leaked into the radio woman three separate times before it stopped.

### 1.2 The trailing verdict
The sentence completes, then doubles back to rate itself.

> ~~"The global scope was the only real news, and it was staggering if you stopped to think about it."~~
> ~~"so I kept going, which is what I do."~~
> ~~"After a few seconds she stopped waiting, and that was one of the things I was learning about Sienna."~~

**Test:** does the trailing clause **add a fact**, or **rate what came before**? Adding is fine — *"which is how Craig Lyle died,"* *"which was all there was to hold,"* *"which is not very."* Rating is not.

### 1.3 The self-ranking sentence
States a thing, then grades its own noun.

> ~~"The air tastes like nothing and nothing is the best thing I have tasted in a month."~~ → **"The air tastes like nothing."**
> ~~"the group had grown its own connective tissue without me organizing it, and that was the best thing I'd learned in three weeks."~~

### 1.4 The vague claim before the real one
A negative or approximate statement, immediately followed by the sentence that actually says it.

> ~~"Twenty minutes later I heard gunshots. **Not close.** Maybe a mile, maybe more."~~ → **"A mile off, maybe more."**
> ~~"The silence after was **a different kind of silence.** The hair on my arms stood up…"~~

**Trap I fell into repeatedly:** I justified the vague half by pointing at the specific half. Wrong direction. **If the next sentence says it properly, the first one is redundant, not set up.**

### 1.5 The restatement paragraph
A paragraph that says in the abstract what the scene just showed in the concrete — **often using the scene's own vocabulary, often in negation**, which is why it reads as concrete and evades detection.

> ~~"Nobody touched her. Nobody bit her. Nobody scratched her or bled on her or breathed on her. They just scared her enough, and the fear did the rest. Every zombie movie I'd ever seen was wrong. The walls didn't matter. The locks didn't matter."~~

Ch3 stated the same conclusion **three times in twelve lines**. GPT caught this; two of my automated detectors scored the paragraph as concrete and missed it.

---

## 2. Frequency eliminates effect

**The strongest lesson in the whole edit.** "It's doing deliberate work" is only true if the reader can notice it. Past a certain density, a construction stops being a choice and becomes wallpaper — and then the defence is describing something that is not happening on the page.

Measured in this manuscript:

| Construction | Was | Now | Note |
|---|---|---|---|
| Sentence-initial *"Not …"* | 210 | ~175 | one per ~800 words |
| Two inside 700 characters | 56 | ~38 | **clusters matter more than the raw count** |
| *"A and B and C"* | 500 | ~465 | |
| Announcing constructions | 22 | 13 | |
| 4+ *"and"* in one sentence | 197 | 196 | mostly legitimate |

**Rules of thumb:**
- **Never two of the same construction inside 700 characters** unless the repetition is the point.
- **Five "and"s in one sentence and none of them register.** The last chapter-1 sentence had five; changing the final one to *but* restored the turn.
- **Twelve "and"s is past every limit.** Split it.

---

## 2.1 Repeated words are lazy unless they are load-bearing

**If a word does not add anything the second time, cut it. If it repeats inside a paragraph, find another word — English has a lot of words.**

> ~~"The boy is on the couch. He has been **on the couch** since seven this morning…"~~ → **"He has been there since seven"**
> ~~"the three who are not are **the ones** screaming… that the **screaming ones** are **the ones** in trouble"~~ → **"the three who are not are screaming… it is the screamers who are in trouble"**

**The exception is anaphora that is doing something**, and the test is whether the repetition is *performing* a mental state:

- *"He says the call came in as a possible stroke. He says the guy was standing in his driveway. He says the guy has not stopped."* — Ruiz reciting, because he cannot process it.
- *"Delia has seen facial droop and she has seen seizure and she has seen the particular blankness…"* — fifteen years of differential diagnosis running and coming up empty.
- *"She thinks about the pasta… She thinks about the bag… She thinks that she should have said something else."*
- *"not something better, just something more"* — groping for the word.

**If you cannot name what the repetition is performing, it is not anaphora. It is the same word twice.**

**Tooling:** `./repscan.py` finds these. It excludes proper nouns automatically and tags likely anaphora rather than hiding it.

```
./repscan.py -n 3 --no-anaphora     # the actionable list
./repscan.py chapter_05.md          # one chapter
```

**Scale, measured across the manuscript:** 3,461 repetitions at 2+ (756 look like anaphora), **267 at 3+**, 25 at 4+. The 2+ tier is not a worklist — one per fifty words, mostly unavoidable. **Work the 3+ tier.** Worst single hit: *"through"* ×7 in one Ch16 paragraph.


---

## 3. The period is the default. "and" has to earn its place

**The burden of proof is on the "and," never on the full stop.** Where a period can replace a clause-joining "and", use the period.

The reason is character, not rhythm. A chained "and" makes the clause after it sound like an afterthought mashed onto the end — as if the thought arrived after the sentence had already started moving, and the speaker took it as it came. **Nate does not speak before he has worked out what he is going to say.** Words mean something to him; that is the whole premise of a boy who keeps a notebook. Every "and" that reads as improvisation contradicts the person writing.

> ~~"She has a list of things worth spending a Friday on **and** this is not on it."~~
> → **"She has a list of things worth spending a Friday on. This is not on it."**
> *The full stop lets the second clause land as the verdict it is. The "and" made it a shrug.*

**This is a voice boundary, not just a style preference.** The run-on chain is available to **Charlene** — she is talking out loud, into a microphone, finding the sentence as she goes, and the improvisation is the point of her. It is not available to Nate. When a chained "and" is right in his narration, it is because the chain *is* the content: things arriving faster than they can be sorted, panic, a body running. That is rare, and it should feel rare.

Compound predicates (*"sweet and cold and perfect"*) are not what this is about. This is about **"and" joining two independent clauses** — the thing `./repscan.py --ands` finds.

**Where the chain does earn it.** Four places, and they are the only four found so far:

1. **Dialogue that is genuinely improvised.** Sienna talking fast, Marcus on the highways, Jim preaching. People do find sentences as they go. Nate, writing, does not.
2. **Panic, where things arrive faster than they can be sorted.** *"the house above me was being torn apart and I was standing in human waste in the dark and I was fifteen years old and I was going to die here"* — the chain is the absence of sorting.
3. **A body doing something involuntary.** The convulsion in the septic tank, the heart-rate feedback loop. The grammar has to run because the body is running.
4. **Dreams.** No transitions, one thing becoming the next. But **the waking gets a full stop** — that is the whole shock.

Everything else takes the period. And note that even inside 1–4, the *last* clause usually wants to break off: the confession, the verdict, the thing the passage was for. *"I did not try."* cannot be the seventh item in a list.

**The scanner under-reports.** It missed the Ch2 opening — *"…and I lay there for a minute…, and my first thought was:"* — because `lay` was not in its verb list and `my first thought` is a determiner phrase, not a bare pronoun. Both are fixed, but read for this fault as well as scanning for it.

### 3.0 Prosody must not fight content

**Does the rhythm do what the sentence describes?**

- **Accumulation gets "and."** Panic, exhaustion, relief, breathless running, a child's inventory, three separate things ceasing in sequence.
- **Diminishment gets commas.** Stillness, silence, held breath, one subject contracting.

> ~~"I stood at the kitchen window **and** didn't move **and** barely breathed."~~
> → **"I stood at the kitchen window, didn't move, barely breathed."**
> *The sentence is about not breathing. Every "and" puts breath back in.*

> ~~"He came back to the church and sat in his chair and folded his hands and said nothing"~~
> → **"He came back to the church, sat in his chair, folded his hands, said nothing"**
> *A man getting smaller in four steps. Commas let him.*

**The distinction that matters:** *several things stopping* is still a list, so the chain is fine. *One subject diminishing* is contraction, and the chain fights it.

### 3.1 Comma splices are a tool, not an error

Running independent clauses together with commas — no conjunction — is what **drowsiness, shock and dissociation** actually sound like. This book has a great deal of all three. Do not "correct" them into compound sentences.

> ~~"Right now it's 2 AM…, **and** I'm falling asleep on a couch with a laptop on my chest **and** a mouth that tastes like Doritos, **and** outside…"~~
> → **"Right now it's 2 AM on a Saturday morning in October in Arkansas, I'm falling asleep on a couch with a laptop on my chest, my mouth tasting like Doritos, and outside, past the gravel lot and the dark tree line, the world is quietly ending, but I don't know yet."**

*Five "and"s to two. The clauses run together at the front, where he is going under. The one surviving "and" opens out to the world. "But" turns at the end. The shape performs the content.*

**The absolute construction** — *"my mouth tasting like Doritos"* — is the tool that makes this work. It attaches a second observation without claiming it is the same kind of thing as the first. *"with a laptop on my chest and a mouth that tastes like Doritos"* yoked an object and a sensation under one preposition, and the grammar asserted a parallel that was not there.


---

## 4. Lists of three: the payload test

In **A and B and C**, ask whether C is the same kind of thing as A and B.

- **Equivalent** → keep the "and"s. *"the beagle and the fox and the turtle"* · *"Skulls and femurs and ribcages"* · *"an engine and wheels and a fuel tank"*
- **C is a payload of a different kind** → commas, so C lands as a shock instead of arriving on schedule.

> ~~"His eyes were red from the day and from the night and from the punch."~~
> → **"His eyes were red from the day, from the night, from the punch."**
> *Two states, then the unspoken subject of the whole scene. "And" before a final item signals the list is closing normally, which softens whatever arrives there.*

**Also keep the "and" when:**
- It's **anaphora doing work** — *"the breathing that Dale taught and Jim taught and Sienna taught by holding still in a forest"*
- It's **comedy** — *"a swollen hand wrapped in a sock and a fever and a spatula."* The delay before the spatula **is** the joke.
- It's **Charlene.** Her entire voice runs on it. Never touch it.

### 4.1 Mixed lists: put the "and" where the meaning binds

A third case, beyond "all commas" or "all and." When some items in a list belong to each other and others don't, **use both** — commas to separate, "and" to bind the pair.

> ~~"the house was rubble **and** the flag was in the mud **and** I was awake **and** Craig was dead **and** the steeple was not swaying"~~
> → **"the house was rubble, the flag lay in the mud, I was awake and Craig was dead, and the steeple was not swaying."**

*The dream had Craig alive and Nate asleep. Waking inverts both — so "I was awake and Craig was dead" is one fact with two halves, not two items. Binding them while the scenery takes commas makes the reversal visible. And the final clause answers the dream's last image, so it sits apart.*

**This sentence had previously been defended as earned accumulation.** It was doing something, but undifferentiated: five facts at identical weight when two were bound and one was the resolution. **"The chain is doing work" is not the end of the question — ask what the chain is doing to the *relationships between items*.**


---

## 5. Do not announce

Grok's line: **"Stop announcing honesty. Honesty is the texture, not the claim."**

Cut on sight:
- ~~"I need to describe it carefully because getting it wrong could kill you."~~
- ~~"Here is what I saw from the steeple and what I did about it."~~
- ~~"I am going to describe it because you need to see what I saw."~~
- ~~"I want you to know about these hours because…"~~
- ~~"I'm not going to narrate the whole conversation because some things are worth more as memories."~~ *(a sentence about not narrating, in place of narrating)*
- ~~"I use that word deliberately because Jim would understand it."~~

**Keep** the ones that are a **confession about method** rather than throat-clearing: *"I should say I didn't want it. That's what the journal should record."*

---

## 6. Winks and delayed-payday tags

Forward-flags cluster without anyone noticing. Ch3 had **three** aimed at Lisa's turning, and one duplicated the section opener six lines later.

**One wink per event. Never two in consecutive paragraphs.**

- ~~"I did not understand one thing about them until Day Thirty-Nine."~~ *(Grok flagged this construction by name)*
- ~~"but I'm getting ahead of myself"~~
- ~~"I was about to watch that framework collapse in three minutes."~~

Grok on the comet: **"Keep it as an unforced plant; do not wink harder."**

---

## 7. Scene or journal, not both

> *"Scene ends; journal entry restates the scene in italics. Either the scene or the entry. Both is a duplicate save file."* — Grok

Journal entries should carry **what only the journal has**: the confession, the number, the thing he won't say aloud. Not a recap of the chapter they close.

Journal #14 was restating its own chapter in the same words — *"The oaks are bronze"* appeared in the prose four paragraphs above.

**Also watch for figures repeating across chapters.** Ch2's *"probably isn't certainly… that gap… A crack"* and Ch3's *"the crack between those two words"* are the same image thirty pages apart. **Only a sequential read finds this.**

### 7.1 Two chapters spending the same detail

A specific image or figure used twice, chapters apart. **Invisible when reading one chapter; obvious reading sequentially.** Three found so far:

| | First use | Second use | Which one keeps it |
|---|---|---|---|
| The Saltines | Ch1b — *"the sleeve of Saltines"* | Ch2 — *"still in their sleeve"* | **Ch2.** The sleeve is how Nate knows they were never opened |
| The gap | Ch2 — *"probably isn't certainly… that gap… A crack"* | Ch3 — *"the crack between those two words"* | **Ch2.** Ch3 restates it thirty pages later |
| The oaks | Ch20 prose — *"The oaks were bronze and amber"* | Ch20 journal — *"The oaks are bronze"* | Both, deliberately — he writes down the one thing that isn't horror |

**Rule:** when a detail appears twice, ask **which use is load-bearing** and let that one have the specific. The other takes the general.

**Exception:** deliberate echo, where the repetition *is* the point — as in the journal example, where a boy who has just killed a man with a hatchet records that the forest is beautiful in the same words he used before he did it.


---

## 8. Description is not the cheapest thing to cut

**The mistake I made and had to reverse.** I treated description-without-event as the obvious target and cut the forest after the tree-stand kill.

**In this book the landscape is the counter-argument, not the wallpaper.** The world staying beautiful and indifferent while people do unforgivable things to each other is the thesis. *"A beautiful lie."* *"The forest was doing the thing it had always done: being beautiful."*

**Atmosphere is off the target list.** The targets are restatement, logistics, and the narrator explaining what a scene meant.

---

## 9. Voice: what each character may not do

Full detail in `characters.md`. The short version:

- **Nate** — long, self-qualifying, appositive-heavy. **Register exceeds understanding**; let that show. Under pressure he gets *more* analytical, and the tell is explaining to people who did not ask.
- **Sienna** — highest *I*-rate in the book. Speaks from the body. **Never classifies.** Where a taxonomy appears in her mouth it is an error — it's Nate's function migrating.
- **Ruth** — shortest speeches. Ends exchanges. *"Well"* is her curse; she never swears. Under pressure the grammar becomes a weapon.
- **Marcus** — constant and brief, shortest sentences, drops subjects. Twenty years of exact language about roads; **no conceptual abstraction.** Two regional markers in the entire book.
- **Maria** — **no questions at all** (one exception, deliberate: *"What are they becoming?"*). Almost no *I*. Leads with the number.
- **Dale** — rare but long. Question-stacks. Recovery vocabulary owned completely. Never gives advice.
- **Jim** — most dialogue in the book. Two registers, and the switch is the character. Under pressure he gets **shorter.**
- **Moss** — highest technical ceiling. Fluent in uncertainty. **Will not reassure.**
- **Charlene** — reported speech, loops, profanity. The only phonetic regional register in the book. **Do not spread it to anyone else; its power is that it appears once.**

**Accent is never rendered phonetically except for Charlene.** The Arkansas River Valley lives in syntax and idiom.

---

## 10. Continuity habits that have caused real errors

- **Ordinal distances between trailers** — Pembrook was "two units down" in Ch1 and "three" in Ch2. Mrs. Watts was simultaneously adjacent to Nate and two from Pembrook.
- **Day-to-weekday arithmetic.** Anchors: **Day 0 = Friday, October 23, 2026.** Day 3 = Monday. Day 37 = Sunday (roadblock). Day 48 = Thursday. Day 50 = Saturday (Jim). Day 51 = Sunday (burial). Day 53 = Tuesday.
- **Ruth's atenolol is a countdown, not a supply.** 25 days at Day 15 → 18 at Day 22 → **zero at Day 40** → resupplied Day 45.
- **Nate is 195 lbs → 165**, 5'9". The number appears in prose seven times.
- **Count what the narrator counts.** Ch7 called the sign in Jim's window "Four words." twice. It reads KEEP CALM. COME INSIDE. DON'T RUN. — six words, three commands. Nate's authority is that he is an accurate observer; every number in his mouth is load-bearing, and a miscount does more damage here than in a book with a looser narrator. Anything invented during revision has to be checked against itself, not just against the rest of the manuscript.
- **The shell sorts byte-wise differently from Ruby.** `chapter_22b_*` sorts *before* `chapter_22.md` in bash and *after* in Ruby. Only the Ruby build is correct. Check collation before handing the file list to any other tool.

---

## 11. Science the book has committed to

- **When the organism uses force.** It does not attack anyone who can get away, and the reason is one word of Moss's in Ch9: activation needs **sustained** elevation of catecholamines. Grab someone mobile and you get thirty seconds before they fight, flee, or die — a spike, and a corpse is only calories. So against a walking, calm person it never uses hands; it stands on the step for forty-five minutes instead. **Against someone who cannot leave, the constraint lifts entirely.** Nate watches it on Day 10 from the steeple: a man whose legs give out on Cedar Street, pinned by the arms and worked on for four minutes — the eye, the cheeks from the inside, the nose bitten off and spat on the concrete — while it screams into him from eight inches. It never goes near his throat and never takes the eye all the way out. **The restraint is the horror:** it hurts him exactly as much as it needs to and stops at a man who can still stand up, because a corpse is calories and a living one is another node. It is not cruelty; cruelty would want something from the suffering. It wants a number in his blood, and pain raises it fastest. This is why a sleeper is the whole danger and why the group's answer is a watch rotation rather than a lock — and it is what makes Craig's fortress an argument against itself, since everyone in it sleeps eight hours a night behind boards. The old note here said herding never escalates to violence. That was wrong.
- **The infection is already in everyone.** It is not transmitted between people and never was. It arrived with Comet Voss in September and has been sitting dormant in every human being since; sustained catecholamine elevation is the **trigger**, not the infection route. Moss's own word in Ch9 is *activation*. The proof was on the page from Day 2 — "Nobody touched her. Nobody bit her. Nobody scratched her or bled on her or breathed on her" — and on the first night there was nothing in Clarksville yet that could have touched anybody. Nate works it out in Ch13's closing entry, withholds it for nine days, and gives it as the fifth point in Ch17. **There is therefore no blood vector**; the hatchet Maria boils for thirty minutes was never a risk, which is the point of the scene.
- **The other three violent modes** stay distinct from that and are not recruitment: hunting (elimination, triggered by a predator approach, as with Blue Polo in Ch13), frenzy (undirected, above the density threshold), and feeding (calories). Craig asks the question directly in Ch12 and Nate answers it from observation plus one word he heard through static; **Moss never confirms it from the lab side.** Leave it that way.

- The organism reads the **downstream sympathetic state** — heart rate, perfusion, volatiles — **not circulating catecholamines.** This matters: metoprolol is a receptor blocker, not a synthesis inhibitor, so a hormone-detector would not be fooled by it. Moss corrects Nate on exactly this in Ch29.
- **Cortisol is HPA-axis and slow. Catecholamines are sympathetic-adrenal and fast.** Not interchangeable. Nate may conflate them *before* Ch29; not after.
- **300 pg/mL for two minutes is Nate's sketch, not a law.** Moss says so. Jim and Caleb both break it.
- The four branches: **blocked, blunted, collapsed, overridden.** Jim is a fifth case and stays unexplained.
- **Civ VI facts are load-bearing in Ch28** and are deliberately wrong in Nate's mouth — he says the War-Cart bonus backwards and misattributes the Ziggurat, then catches both later. **Do not "fix" them.**

---

## 12. Process notes

**What worked:** reading sequentially, line by line. Every fault in this file that matters was found by reading, or by the author flagging it. Faults found by grep were mostly the trivial ones.

**What did not work:** automated detection. Three separate detectors — abstraction density, vocabulary recycling, lexical patterns — returned false negatives on the clearest example in the book, because the fault is structural and has no fixed wording.

**Standing bias to correct for:** I default to defending a construction as deliberate. Check the frequency first. If it appears 200 times, it is not deliberate, whatever it is doing in any single instance.

**The book is long.** 139,000 words, roughly 440–465 printed pages, about 20,000 above the usual ceiling for a debut. Line editing recovers a few hundred words per chapter at best. **If length is the goal, it needs a structural cut, and that is the author's call.**
