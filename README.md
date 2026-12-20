# word_prediction

A small n-gram word predictor written in pure Python. It counts which words follow which contexts in a text corpus, turns those counts into probabilities, and generates text by sampling from them.

No dependencies beyond the standard library.

## How it works

1. **Tokenize.** Text is lowercased and split into words (letters and apostrophes) plus `.` `,` `!` `?`, which are kept as their own tokens.
2. **Count.** For every context of 1 to `n` words, `train` records how often each word follows it.
3. **Normalize.** `to_probabilities` turns each context's counts into relative frequencies.
4. **Generate.** `generate` takes a starting phrase and repeatedly samples the next word from the distribution of the last `n` words. If that context was never seen, it backs off to a shorter one (`n-1`, `n-2`, ... down to 1). If even the last single word is unseen, generation stops.
5. **Detokenize.** Tokens are joined back into text, attaching punctuation to the previous word.

Because next words are sampled with `random.choices` and weighted by frequency, the output varies between runs. More frequent continuations are more likely, but not guaranteed.

## Requirements

- Python 3.8+

## Usage

1. Put your training text in a file named `raw_text.txt` in the project root (UTF-8). Larger corpora give better results.
2. Run the script:

   ```bash
   python word_predict.py
   ```

3. Type a starting phrase at the `> ` prompt. The script generates 30 tokens for each of `n = 1`, `2` and `3` so you can compare them:

   ```
   > once upon a
   ===== n = 1 =====
   >> ...

   ===== n = 2 =====
   >> ...

   ===== n = 3 =====
   >> ...
   ```

   (Output depends on your corpus.)

## Choosing `n`

- **Low `n` (1):** Highly varied but often incoherent, since only the last word is considered.
- **Higher `n` (3+):** More fluent and closer to the source text, but it can repeat passages of the corpus verbatim, and unseen contexts become more common (handled by back-off).

## Limitations

- Frequency-based only: no smoothing beyond back-off, and no understanding of meaning.
- The tokenizer only handles lowercase Latin letters and apostrophes, so digits, accented characters and other punctuation are dropped.
- The words in a starting phrase that never appear in the corpus produce no continuation.
- Memory grows quickly with corpus size and `n`, since every context is stored.
-
