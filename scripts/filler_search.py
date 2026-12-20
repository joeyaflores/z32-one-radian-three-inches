"""Search for the word that completes "one radian and three inches" in Z32.

The 23-letter core ONERADIANANDTHREEINCHES is fixed, and every 9-letter word in
wordfreq's top 50,000 English words is tried before it and after it. A word
counts as a fit when the 32-letter result satisfies Z32's repeated symbols.
"""
from wordfreq import top_n_list

from common import Z32_REPEATS, fits

CORE = "ONERADIANANDTHREEINCHES"
assert len(CORE) == 23

top_words = top_n_list("en", 50000)
rank_of = {w.upper(): i for i, w in enumerate(top_words, 1)}
nine_letter_words = [w.upper() for w in top_words
                     if len(w) == 9 and w.isalpha() and w.isascii()]
print(f"Core: {CORE} ({len(CORE)} letters)")
print(f"9-letter alphabetic words in wordfreq's top 50,000: {len(nine_letter_words)}")
print()

fits_before = [w for w in nine_letter_words if fits(w + CORE)]
fits_after = [w for w in nine_letter_words if fits(CORE + w)]
print(f"Words that fit before the core ({len(fits_before)}):")
for w in fits_before:
    print(f"   {w.lower():10s} rank {rank_of[w]:>6,}  -> {w} {CORE}")
print(f"Words that fit after the core ({len(fits_after)}):")
for w in fits_after:
    print("  ", w.lower())
print()

print("Why every fit starts with ES (word first, 1-based positions):")
pattern = "?" * 9 + CORE
for symbol, (first, second) in Z32_REPEATS.items():
    print(f"  symbol '{symbol}': pos {first + 1} <-> pos {second + 1}. Pos {second + 1} is core letter "
          f"'{pattern[second]}', so letter {first + 1} of the word must be '{pattern[second]}'.")
print("  Pos 26 is the second E of THREE. Pos 32 is the final S of INCHES.")
print("  Pos 14 is the first A of RADIAN. That forces the pattern ES???A???.")
print("A word after the core can never fit, because positions 6 and 14 would be D and H.")
print()
print(f"{len(fits_before)} words fit before the core and {len(fits_after)} after. "
      "ESTIMATED is the one that reads as natural English.")
