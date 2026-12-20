"""Check the plaintext candidate against the three repeated symbols in Z32.

It prints the symbol-to-letter key the candidate implies and how many symbols
each letter needs, compared with Zodiac's Z408 key. It also estimates how often
a random English-like string would pass the same check, using letter
frequencies from the wordfreq word list.
"""
from collections import Counter

from wordfreq import top_n_list, word_frequency

from common import CANDIDATE, Z32, Z32_REPEATS, Z408_HOMOPHONES, fits

print("Z32 cipher  :", Z32, f"({len(Z32)} symbols)")
print("Candidate   :", CANDIDATE, f"({len(CANDIDATE)} letters)")
print("Reading     : ESTIMATED ONE RADIAN AND THREE INCHES")
print()

print("Repeated symbols in Z32 (1-based positions) and the candidate's letters there:")
for symbol, positions in Z32_REPEATS.items():
    letters = [CANDIDATE[i] for i in positions]
    verdict = "match" if len(set(letters)) == 1 else "conflict"
    print(f"  '{symbol}' at {[p + 1 for p in positions]} -> {letters}  {verdict}")
print("Fits all repeats:", "yes" if fits(CANDIDATE) else "no")
print()

print("Position, symbol and letter:")
for i, (s, c) in enumerate(zip(Z32, CANDIDATE), 1):
    print(f"  {i:2d}  {s}  {c}")
print()

symbol_to_letter = dict(zip(Z32, CANDIDATE))
symbols_by_letter = {}
for s, c in symbol_to_letter.items():
    symbols_by_letter.setdefault(c, []).append(s)
print(f"Distinct symbols: {len(symbol_to_letter)}  ->  plaintext letters used: {len(symbols_by_letter)}")
print("Symbols needed per letter, against Zodiac's Z408 key:")
for c in sorted(symbols_by_letter):
    n_symbols = len(symbols_by_letter[c])
    flag = "  (more than Z408)" if n_symbols > Z408_HOMOPHONES[c] else ""
    print(f"  {c}: {n_symbols} symbol(s) {''.join(symbols_by_letter[c])!r:10s} Z408 had {Z408_HOMOPHONES[c]}{flag}")
print()

# Letter frequencies from the top 50,000 words, each word weighted by how often it is used.
letter_weight = Counter()
for w in top_n_list("en", 50000):
    if w.isalpha() and w.isascii():
        f = word_frequency(w, "en")
        for ch in w.upper():
            letter_weight[ch] += f
total_weight = sum(letter_weight.values())
letter_freq = {c: letter_weight[c] / total_weight for c in letter_weight}
p_pair_match = sum(v * v for v in letter_freq.values())
n_constraints = sum(len(v) - 1 for v in Z32_REPEATS.values())
p_fit = p_pair_match ** n_constraints
print("Chance that a random string fits Z32's repeats, treating positions as independent:")
print(f"  With English letter frequencies, P(two positions match) = {p_pair_match:.4f}")
print(f"  P(all {n_constraints} repeat constraints) = {p_fit:.3e}  ~ 1 in {1 / p_fit:,.0f}")
print(f"  With uniform letters: 1 in {26 ** n_constraints:,}")

over_z408 = [c for c in sorted(symbols_by_letter) if len(symbols_by_letter[c]) > Z408_HOMOPHONES[c]]
print()
print(f"All {len(Z32_REPEATS)} repeats are satisfied, with {len(symbol_to_letter)} symbols "
      f"for {len(symbols_by_letter)} letters. Letters needing more symbols than in Z408: "
      f"{', '.join(over_z408) or 'none'}.")
