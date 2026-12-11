# An index for ten million chunks

**Hard** · retrieval · [Practice online](https://aileak.zip/practice/ann-10m)

You embed ten million wiki chunks, width 768, and need interactive search. Design the index, the update path, and the quality check.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Does this need a cluster on day one?
- How does a chunk edited today get found tonight?
- What number tells you the approximate index is good enough?

</details>

<details><summary>Reference answer</summary>

Ten million vectors of 768 float32 is about 30 GB before overhead. That fits on one roomy machine as an HNSW or IVF index, and it does not yet force a distributed system. Build HNSW in batches offline, memory-map it, and keep a small brute-force side index for chunks newer than the last build so a page edited five minutes ago is still findable. A nightly merge folds the side index in.

Metadata filters (product, locale, visibility) should be applied as a pre-filter if the filter is selective, or as a post-filter with a higher candidate count if it is not. Measure recall against an exact flat scan on a sample of 1,000 queries, and publish recall@10 at the latency you will actually serve. If recall falls when you tighten the search beam, you have a knob, not a mystery. Re-embed when you change models. Do not mix two embedding models in one index.

#### Review criteria

- A size estimate in bytes.
- A side index for fresh chunks.
- Recall measured against exact search.
- Filters have a plan.
- One embedding model per index.

</details>
