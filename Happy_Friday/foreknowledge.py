#!/usr/bin/env python3
"""
foreknowledge.py — find knowledge Nate has before he earns it.

The book is a retrospective journal, so the narrator always knows more than
the boy in the scene. That is legitimate up to a point: it stops being
legitimate when an early chapter uses a term, a rule, or a caveat that a
later chapter is supposed to deliver. Three of these have already cost a
scene its discovery:

  * Ch3 said "I still don't know why" about the sun-facing, which Ch29
    explains in full, and flashed forward to Moss's reaction.
  * Ch4 called it "an alien organism" on Day 3. He does not learn it is
    not terrestrial until Moss's broadcast reaches the CB on Day 8.
  * Ch5 wrote "In small numbers, they didn't dismantle structures" on
    Day 3 — the density caveat, nine days before the idea exists, and
    the exact caveat Ch16 exists to deliver.

Each CONCEPT below names the file that earns it. Anything appearing in an
earlier file, in reading order, is reported. Reading order is byte-wise
sort, which is what combine_chapters.rb uses.

Hits are candidates, not verdicts. A coinage may legitimately be repeated
after it is coined; the check is whether the FIRST use is in the right
place. Read every hit before cutting.

Usage
  ./foreknowledge.py              check every concept
  ./foreknowledge.py alien        check concepts whose name matches
"""
import re, sys, glob, os

# concept            earned in                pattern
CONCEPTS = [
    ("alien-origin",   "chapter_09.md", r"\balien\b|extraterrestrial|not from here|panspermia|terrestrial phylogeny"),
    ("density-thresh", "chapter_11.md", r"density threshold|critical mass|spatial density"),
    ("photosynthesis", "chapter_29.md", r"photosynth\w*|chlorophyll|solar panel"),
    ("rooting",        "chapter_28.md", r"\brooted\b|\brooting\b|sessile"),
    ("catecholamine",  "chapter_09.md", r"catecholamine"),
    ("dr-moss",        "chapter_09.md", r"\bMoss\b|Eleanor"),
    ("the-emitter",    "chapter_18.md", r"\bemitter\b"),
    ("turned-coinage", "chapter_02.md", r"\bthe Turned\b"),
    ("trapdoor",       "chapter_04.md", r"\btrapdoor\b"),
    ("stress-juice",   "chapter_04.md", r"stress juice"),
    ("playlist",       "chapter_05.md", r"\bPLAYLIST\b"),
    ("hunter-mode",    "chapter_08.md", r"hunting posture|the bark\b|stalking run"),
    ("they-eat",       "chapter_08.md", r"eating the dead|feeding on the dead|eat(?:ing)? people"),
    ("beta-blocker",   "chapter_04.md", r"beta.?blocker|metoprolol|atenolol|propranolol"),
    ("commitment",     "chapter_11.md", r"commitment device|watch rotation"),
]


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    files = sorted(glob.glob('chapter_*.md'))          # byte-wise, as Ruby does
    order = {f: i for i, f in enumerate(files)}
    want = sys.argv[1].lower() if len(sys.argv) > 1 else None

    total = 0
    for name, earned, pattern in CONCEPTS:
        if want and want not in name:
            continue
        if earned not in order:
            print(f"!! {name}: {earned} not found"); continue
        rx = re.compile(pattern, re.I)
        early = []
        for f in files:
            if order[f] >= order[earned]:
                break
            for m in rx.finditer(open(f, encoding='utf-8').read()):
                s = max(0, m.start() - 60)
                early.append((f, m.group(0), ' '.join(
                    open(f, encoding='utf-8').read()[s:m.end() + 60].split())))
        if early:
            total += len(early)
            print(f"\n{name}  (earned in {earned})  — {len(early)} earlier use(s)")
            for f, hit, ctx in early:
                print(f"   [{f.replace('chapter_','ch').replace('.md','')}] {hit!r}")
                print(f"        ...{ctx}...")
    print(f"\n{total} candidate(s). Read each one; a coinage may be legitimately"
          f" restated after it is coined.")


if __name__ == '__main__':
    main()
