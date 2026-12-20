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
    inpt = input('> ')
    # Use your own file to train
    with open("raw_text.txt", encoding="utf-8") as f:
        CORPUS = f.read()

        for N in (1, 2, 3):
            counts = train(CORPUS, n=N)
            probs = to_probabilities(counts)

            print(f"===== n = {N} =====")
            print('>>', generate(probs, inpt, n=N, length=30), end='\n\n')
