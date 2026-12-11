# Deduplicating text before a pretrain

**Medium** · data · [Practice online](https://aileak.zip/practice/dedup-pretrain)

You are about to train on a crawl. Copies of the same article appear dozens of times, and some benchmark questions appear in the crawl. Design the dedupe.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Why is hashing the whole page not enough?
- What do you do with a benchmark that showed up in the crawl?
- What do you record for the next run?

</details>

<details><summary>Reference answer</summary>

Exact hash dedupe is the first pass and it is not enough, because the copies differ by a cookie banner. Use a near-duplicate pass: shingles or minhash, and collapse documents above a similarity you set by looking at samples, not by a default you found in a post. Keep one copy, and keep a count, because a document that appeared a thousand times is a different training decision from one that appeared twice.

Separately, remove evaluation material. Take the prompts and answers of every benchmark you will later quote, and strip crawl documents that overlap them above a threshold. Do this even when it is tedious. A model that memorized the benchmark is not a result.

Write down what you removed and a before/after token count. The next run should be able to repeat the filter from the notes.

#### Review criteria

- Exact dedupe, then near-duplicate.
- The threshold comes from a sample you looked at.
- Keep a multiplicity count.
- Benchmarks are stripped on purpose.
- The filter is written down so it can be rerun.

</details>
