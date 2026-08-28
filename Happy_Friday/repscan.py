#!/usr/bin/env python3
"""
repscan.py — find lazily repeated words in Happy Friday.

Flags content words used more than once inside a single paragraph. Repetition is
fine when it is performing something (anaphora); it is lazy when the second use
adds nothing and a synonym exists. See style-guide.md §2.1.

Two filters keep the signal usable:

  * Proper nouns are excluded automatically. Any word that appears capitalised
    mid-sentence anywhere in the manuscript is treated as a name and skipped, so
    Chick-fil-A, FEMA, Whataburger and every character drop out on their own.

  * Likely anaphora is tagged, not hidden. If the repeated word begins two or
    more clauses it is marked ANAPH? — probably deliberate, check before cutting.
    "Zombies are dead. Zombies rot. Zombies shamble." is not a defect.

Usage
  ./repscan.py                       every chapter, 2+ repeats
  ./repscan.py -n 3                  only 3+ repeats
  ./repscan.py --no-anaphora         hide the ANAPH?-tagged hits
  ./repscan.py chapter_05.md         one or more specific files
  ./repscan.py -n 3 --no-anaphora chapter_0*.md
"""
import re, sys, glob, os, argparse
from collections import Counter

FUNCTION_WORDS = set("""
a an the and or but of to in is was were be been am are it its that this these those he she they i
you we me him her his their my your our as at by for from on with not no so if then than when what
which who whom had have has do did does there here about into over under out up down off will would
could should can may might must all one two three some any each other another because just like very
only also still even own now back more most being said says say where why how
""".split())

STRIP = '.,;:!?"*—()[]\'…'


def words(text):
    return [w.strip(STRIP).lower() for w in text.split()]


def proper_nouns(files):
    """Words seen capitalised mid-sentence anywhere — treat as names."""
    found = set()
    for f in files:
        text = open(f, encoding='utf-8').read()
        for m in re.finditer(r'(?<=[a-z,] )([A-Z][a-z]{2,})', text):
            found.add(m.group(1).lower())
    return found


def looks_like_anaphora(word, paragraph):
    """Does the word begin two or more clauses? Then it is probably deliberate."""
    pattern = r'(?:^|[.;:—]\s+|\b(?:and|but)\s+)(?:\w+\s+){0,2}' + re.escape(word) + r'\b'
    return len(re.findall(pattern, paragraph, re.I)) >= 2



# --- "and" joining two independent clauses: candidates for a full stop ---
IRREGULAR = (r"is|was|were|are|has|have|had|does|did|do|will|would|can|could|should|"
             r"lay|lie|lies|went|got|came|took|made|said|saw|knew|felt|ran|sat|"
             r"stood|kept|told|left|held|gave|began|meant|thought|found")

# "and" + subject + verb. The subject may be a determiner phrase ("my first
# thought was"), so allow a short gap before the verb.
CLAUSE_AND = re.compile(
    r'\b(and)\s+'
    r'(I|he|she|it|they|we|you|this|that|there|my|his|her|their|our|its|'
    r'[A-Z][a-z]+)\s+'
    r'(?:[a-z]+\s+){0,2}'
    r"(" + IRREGULAR + r"|[a-z]+ed|[a-z]+s)\b")


VERB = re.compile(r"\b(is|was|were|are|has|have|had|does|did|do|will|would|can|could|"
                  r"should|said|says|went|came|stood|sat|looked|knew|felt|lay|got|took|"
                  r"made|saw|ran|kept|told|left|held|gave|thought|found|"
                  r"[a-z]{3,}ed|[a-z]{4,}s)\b")


def clause_ands(files):
    """Find 'and' that yokes two independent clauses. Often wants a full stop.

    One hit per sentence. Sentences with a single 'and' come first: those are the
    cleanest candidates, where the conjunction is running past a clause that
    should land on its own.
    """
    hits = []
    for f in sorted(files):
        text = re.sub(r'^#.*$', '', open(f, encoding='utf-8').read(), flags=re.M)
        for para in text.split('\n\n'):
            p = ' '.join(para.split())
            if len(p.split()) < 12 or p.startswith(('*', '>', '|')):
                continue
            for sent in re.split(r'(?<=[.!?])\s+', p):
                m = CLAUSE_AND.search(sent)
                if not m:
                    continue
                # the left side must itself be a clause, or it is just a noun pair
                if not VERB.search(sent[:m.start()]):
                    continue
                hits.append({'file': f, 'n_and': len(re.findall(r'\band\b', sent)),
                             'sent': sent})
    return sorted(hits, key=lambda h: (h['n_and'], h['file']))


def scan(files, min_repeats=2, skip_anaphora=False):
    names = proper_nouns(files)
    hits = []
    for f in sorted(files):
        text = re.sub(r'^#.*$', '', open(f, encoding='utf-8').read(), flags=re.M)
        for para in text.split('\n\n'):
            p = ' '.join(para.split())
            if len(p.split()) < 20 or p.startswith(('*', '>', '|')):
                continue
            candidates = [w for w in words(p)
                          if w and w not in FUNCTION_WORDS and len(w) > 3 and w not in names]
            for word, n in Counter(candidates).items():
                if n < min_repeats:
                    continue
                anaphora = looks_like_anaphora(word, p)
                if anaphora and skip_anaphora:
                    continue
                hits.append({'n': n, 'anaphora': anaphora, 'word': word,
                             'file': f, 'para': p})
    return sorted(hits, key=lambda h: (-h['n'], h['file']))


def main():
    ap = argparse.ArgumentParser(description="Find lazily repeated words within paragraphs.")
    ap.add_argument('files', nargs='*', help="chapter files (default: all)")
    ap.add_argument('-n', '--min', type=int, default=2, help="minimum repeats (default 2)")
    ap.add_argument('--no-anaphora', action='store_true', help="hide likely-deliberate repetition")
    ap.add_argument('-c', '--context', type=int, default=105, help="chars of paragraph to show")
    ap.add_argument('--ands', action='store_true', help="instead: find 'and' yoking two independent clauses")
    args = ap.parse_args()

    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    files = args.files or sorted(glob.glob('chapter_*.md'))
    if not files:
        sys.exit("no chapter files found")

    if args.ands:
        hits = clause_ands(files)
        print(f"{len(hits)} clause-joining 'and' across {len(files)} files\n")
        for h in hits:
            label = h['file'].replace('chapter_', 'ch').replace('.md', '')
            print(f"[{label:>4}] {h['n_and']} and  {h['sent'][:args.context + 40]}")
        return

    hits = scan(files, args.min, args.no_anaphora)
    flagged = sum(1 for h in hits if h['anaphora'])
    print(f"{len(hits)} repetitions at {args.min}+ across {len(files)} files "
          f"({flagged} tagged as probable anaphora)\n")

    for h in hits:
        label = h['file'].replace('chapter_', 'ch').replace('.md', '')
        tag = 'ANAPH?' if h['anaphora'] else '      '
        print(f"[{label:>4}] {h['word']:<15} x{h['n']} {tag}  ...{h['para'][:args.context]}")


if __name__ == '__main__':
    main()
