import random
import re
from collections import Counter, defaultdict

_tokenize = re.compile(r"[a-z']+|[.,!?]")
_detokenize = re.compile(r"\s+([.,!?])")

def tokenize(text):
    """Split text into lowercase words, keeping . , ! ? as their own tokens."""
    return _tokenize.findall(text.lower())

def detokenize(tokens):
    """Join tokens back into text, attaching punctuation to the previous word."""
    return _detokenize.sub(r"\1", " ".join(tokens))

def train(text, n=2):
    """Count which word follows every context of 1..n words."""
    words = tokenize(text)
    counts = defaultdict(Counter)
    for order in range(1, n + 1):
        for i in range(len(words) - order):
            context = tuple(words[i:i + order])
            counts[context][words[i + order]] += 1
    return counts

def to_probabilities(counts):
    probs = {}
    for context, followers in counts.items():
        total = sum(followers.values())
        probs[context] = {w: c / total for w, c in followers.items()}
    return probs

def find_context(probs, words, n):
    """Use the last n words; back off to shorter contexts if unseen."""
    context = tuple(words[-n:])
    while context:
        if context in probs:
            return context
        context = context[1:]
    return None

def sample_next(probs, words, n):
    context = find_context(probs, words, n)
    if context is None:
        return None
    candidates = list(probs[context].keys())
    weights = list(probs[context].values())
    return random.choices(candidates, weights=weights)[0]

def generate(probs, start, n=2, length=30):
    result = tokenize(start)
    for _ in range(length):
        nxt = sample_next(probs, result, n)
        if nxt is None:
            break
        result.append(nxt)
    return detokenize(result)


if __name__ == "__main__":
    # To use your own text instead, uncomment these two lines:
    inpt = input('> ')
    with open("raw_text.txt", encoding="utf-8") as f:
        CORPUS = f.read()

        for N in (1, 2, 3):
            counts = train(CORPUS, n=N)
            probs = to_probabilities(counts)

            print(f"===== n = {N} =====")
            print('>>', generate(probs, inpt, n=N, length=30), end='\n\n')
