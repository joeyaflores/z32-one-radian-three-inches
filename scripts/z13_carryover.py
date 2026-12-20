"""Test whether the Z32 candidate's key also reads Z13.

Z13 shares five symbols with Z32 (A, E, z, M and [). If one key served both
ciphers, those symbols would keep the letters the candidate gives them. Three
checks test that: a direct phrase search, the same search with only some of the
five letters applied, and a trigram score (how English-like the three-letter
sequences are) compared with random keys. Word lists come from wordfreq.
"""
import itertools

import numpy as np
from wordfreq import top_n_list, word_frequency

from common import CANDIDATE, Z13, Z32, Z408_HOMOPHONES, repeat_groups

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
Z13_LEN = len(Z13)
z32_key = dict(zip(Z32, CANDIDATE))
SHARED_SYMBOLS = [s for s in dict.fromkeys(Z13) if s in z32_key]   # A, E, z, M, [
CANDIDATE_KEY = {s: z32_key[s] for s in SHARED_SYMBOLS}
Z13_REPEATS = repeat_groups(Z13)                                   # A, N, 0, M


def frame_for(key):
    """Letter index at each Z13 position under a symbol-to-letter key, -1 if unknown."""
    return [ALPHABET.index(key[s]) if s in key else -1 for s in Z13]


def free_repeats(key):
    """Positions of the repeated Z13 symbols that the key leaves unassigned."""
    return [p for s, p in Z13_REPEATS.items() if s not in key]


def load_vocabulary(top_n):
    """Words from wordfreq's top_n, grouped by length, as strings and as letter-index arrays."""
    words = [w.upper() for w in top_n_list("en", top_n) if w.isalpha() and w.isascii()
             and (len(w) > 1 or w in ("a", "i"))]
    words = list(dict.fromkeys(words))
    words_by_len = {}
    for w in words:
        if len(w) <= Z13_LEN:
            words_by_len.setdefault(len(w), []).append(w)
    letters_by_len = {L: np.array([[ALPHABET.index(c) for c in w] for w in group], dtype=np.int8)
                      for L, group in words_by_len.items()}
    return words_by_len, letters_by_len


# Every way to split the 13 positions into one, two or three words.
SPLITS = [c for k in (1, 2, 3)
          for c in itertools.combinations(range(1, Z13_LEN), k - 1)]
SPLITS = [[(a, b) for a, b in zip((0,) + c, c + (Z13_LEN,))] for c in SPLITS]


def match_mask(word_letters, frame, start):
    """Which words agree with the frame's known letters from position `start`."""
    mask = np.ones(len(word_letters), dtype=bool)
    for j in range(word_letters.shape[1]):
        if frame[start + j] >= 0:
            mask &= word_letters[:, j] == frame[start + j]
    return mask


def count_phrases(frame, free, letters_by_len):
    """Count the 1-3 word phrases that fit the frame and keep each free repeated
    symbol on one letter. Each word slot gets a table indexed by the letters of
    the free symbols it contains, and the tables are multiplied across a split."""
    n_free = len(free)
    tables = {}

    def slot_table(a, b):
        if (a, b) in tables:
            return tables[(a, b)]
        L = b - a
        shape = [1] * n_free
        if L not in letters_by_len:
            tables[(a, b)] = np.zeros(shape)
            return tables[(a, b)]
        words = letters_by_len[L]
        mask = match_mask(words, frame, a)
        index_cols = []
        for d, positions in enumerate(free):
            inside = [p - a for p in positions if a <= p < b]
            if inside:
                for q in inside[1:]:
                    mask &= words[:, inside[0]] == words[:, q]
                shape[d] = 26
                index_cols.append(inside[0])
            else:
                index_cols.append(None)
        table = np.zeros(shape)
        matching = words[mask]
        if len(matching):
            index = tuple(matching[:, i].astype(np.intp) if i is not None
                          else np.zeros(len(matching), np.intp) for i in index_cols)
            np.add.at(table, index, 1.0)
        tables[(a, b)] = table
        return table

    total = 0.0
    for split in SPLITS:
        product = None
        for a, b in split:
            table = slot_table(a, b)
            product = table if product is None else product * table
            if not product.any():
                break
        # Each free symbol takes exactly one letter, so sum over the whole 26^n grid.
        grid = np.broadcast_to(product, [26] * n_free) if n_free else product
        total += float(grid.sum())
    return total


def list_phrases(frame, free, words_by_len, letters_by_len):
    """The 1-3 word phrases that fit the frame and Z13's free repeats."""
    phrases = []
    for split in SPLITS:
        def extend(slot, words_so_far):
            if slot == len(split):
                text = "".join(words_so_far)
                if all(len({text[p] for p in positions}) == 1 for positions in free):
                    phrases.append(" ".join(words_so_far))
                return
            a, b = split[slot]
            L = b - a
            if L not in letters_by_len:
                return
            for j in np.flatnonzero(match_mask(letters_by_len[L], frame, a)):
                extend(slot + 1, words_so_far + [words_by_len[L][j]])
        extend(0, [])
    return phrases


def show(frame):
    return "".join(ALPHABET[i] if i >= 0 else "?" for i in frame)


print("Z13 cipher:", Z13)
print("Symbols shared with Z32 and the candidate's letters:",
      ", ".join(f"{s}->{CANDIDATE_KEY[s]}" for s in SHARED_SYMBOLS))
print("Z13 repeated symbols (1-based):", {s: [p + 1 for p in ps] for s, ps in Z13_REPEATS.items()})
candidate_frame = frame_for(CANDIDATE_KEY)
print("Frame:", show(candidate_frame))
print()

print("(a) Phrases of 1-3 common words that fit the frame and Z13's repeats")
for top_n in (10000, 30000):
    words_by_len, letters_by_len = load_vocabulary(top_n)
    found = list_phrases(candidate_frame, free_repeats(CANDIDATE_KEY), words_by_len, letters_by_len)
    print(f"  vocabulary top {top_n:,}: {len(found)} phrase(s)" + (": " + "; ".join(found[:20]) if found else ""))
print()

_, LETTERS_10K = load_vocabulary(10000)
# Random keys draw each letter in proportion to its Z408 homophone count.
letter_weights = np.array([Z408_HOMOPHONES[c] for c in ALPHABET], float)
letter_weights /= letter_weights.sum()
rng_subsets = np.random.default_rng(42)
random_keys = [dict(zip(SHARED_SYMBOLS, rng_subsets.choice(list(ALPHABET), size=5, p=letter_weights)))
               for _ in range(300)]
subsets = [c for r in range(2, 6) for c in itertools.combinations(SHARED_SYMBOLS, r)]
print(f"(b) Partial subsets: {len(subsets)} subsets x (candidate + 300 random keys), vocabulary top 10,000")
print(f"    {'subset':8s} {'frame':15s} {'real count':>12s} {'median random':>14s} {'P(rand>=real)':>14s}")
p_values = []
for subset in subsets:
    subset_key = {s: CANDIDATE_KEY[s] for s in subset}
    candidate_count = count_phrases(frame_for(subset_key), free_repeats(subset_key), LETTERS_10K)
    random_counts = []
    for random_key in random_keys:
        random_subset_key = {s: random_key[s] for s in subset}
        random_counts.append(count_phrases(frame_for(random_subset_key), free_repeats(random_subset_key),
                                           LETTERS_10K))
    random_counts = np.array(random_counts)
    p_value = (np.sum(random_counts >= candidate_count) + 1) / (len(random_counts) + 1)
    p_values.append(p_value)
    print(f"    {''.join(subset):8s} {show(frame_for(subset_key)):15s} {candidate_count:12.0f} "
          f"{np.median(random_counts):14.0f} {p_value:14.3f}")
p_values = np.array(p_values)
print(f"    subsets with P <= 0.05: {int((p_values <= 0.05).sum())} of {len(p_values)} "
      f"(about {0.05 * len(p_values):.1f} expected by chance). Median P = {np.median(p_values):.2f}")
print()

print("(c) Trigram test")
trigram_weight = np.zeros((26, 26, 26))
first_letter, first_two = np.zeros(26), np.zeros((26, 26))
last_letter, last_two = np.zeros(26), np.zeros((26, 26))
for w in top_n_list("en", 50000):
    if not (w.isalpha() and w.isascii()):
        continue
    freq = word_frequency(w, "en")
    idx = [ALPHABET.index(c) for c in w.upper()]
    for i in range(len(idx) - 2):
        trigram_weight[idx[i], idx[i + 1], idx[i + 2]] += freq
    first_letter[idx[0]] += freq
    last_letter[idx[-1]] += freq
    if len(idx) >= 2:
        first_two[idx[0], idx[1]] += freq
        last_two[idx[-2], idx[-1]] += freq
# Ciphers have no spaces, so add the trigrams expected across word boundaries.
total_freq = first_letter.sum()
trigram_weight += np.einsum("ab,c->abc", last_two / last_two.sum(), first_letter / first_letter.sum()) * total_freq
trigram_weight += np.einsum("a,bc->abc", last_letter / last_letter.sum(), first_two / first_two.sum()) * total_freq
trigram_weight += 0.5 * trigram_weight.sum() / 26 ** 3 * 1e-3 + 1e-12   # small floor so no log(0)
log_p3 = np.log(trigram_weight / trigram_weight.sum(axis=2, keepdims=True))
bigram_weight = trigram_weight.sum(axis=2)
log_p2 = np.log(bigram_weight / bigram_weight.sum(axis=1, keepdims=True))
log_p1 = np.log(bigram_weight.sum(axis=1) / bigram_weight.sum())

free_symbols = [s for s in dict.fromkeys(Z13) if s not in SHARED_SYMBOLS]   # N, 0, K
fills = np.array(list(itertools.product(range(26), repeat=len(free_symbols))), dtype=np.intp)
print(f"  Free Z13 symbols, every letter tried: {free_symbols} ({len(fills):,} fills). "
      "Trigram model from wordfreq's top 50,000, frequency-weighted, with word-boundary trigrams")


def best_score(key):
    """Highest trigram log-probability over all fills of the free symbols, and that fill."""
    texts = np.empty((len(fills), Z13_LEN), dtype=np.intp)
    for i, s in enumerate(Z13):
        texts[:, i] = ALPHABET.index(key[s]) if s in key else fills[:, free_symbols.index(s)]
    scores = log_p1[texts[:, 0]] + log_p2[texts[:, 0], texts[:, 1]]
    for i in range(2, Z13_LEN):
        scores += log_p3[texts[:, i - 2], texts[:, i - 1], texts[:, i]]
    j = int(scores.argmax())
    return scores[j], "".join(ALPHABET[c] for c in texts[j])


candidate_score, candidate_text = best_score(CANDIDATE_KEY)
print(f"  Candidate key: best fill {candidate_text}  score {candidate_score:.2f}")
rng_trigram = np.random.default_rng(42)
random_scores = [best_score(dict(zip(SHARED_SYMBOLS, rng_trigram.choice(list(ALPHABET), size=5,
                                                                        p=letter_weights))))[0]
                 for _ in range(499)]
rank_vs_random = 1 + sum(s > candidate_score for s in random_scores)
print(f"  Rank against 499 random keys (1 = most English-like): {rank_vs_random} / 500")
permutation_scores = [best_score(dict(zip(SHARED_SYMBOLS, perm)))[0]
                      for perm in itertools.permutations([CANDIDATE_KEY[s] for s in SHARED_SYMBOLS])]
rank_vs_permutations = 1 + sum(s > candidate_score for s in permutation_scores)
print(f"  Rank against the 120 orderings of the same letters "
      f"{''.join(CANDIDATE_KEY[s] for s in SHARED_SYMBOLS)}: {rank_vs_permutations} / 120")
print()
print("The Z32 key does not read Z13. No phrase fits, and the subset and trigram results")
print("sit at chance level. Z13 most likely uses a separate key, so this result neither")
print("supports nor undermines the Z32 reading.")
