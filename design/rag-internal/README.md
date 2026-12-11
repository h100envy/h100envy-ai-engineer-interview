# RAG over an internal wiki

**Medium** · rag · [Practice online](https://aileak.zip/practice/rag-internal)

A company wants answers grounded in a 40,000-page internal wiki that changes daily. Staff will ask questions in a chat box. Design the pipeline. Say how a page becomes searchable, how a question is answered, and how you know the answer did not invent a policy.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- What is the unit you embed?
- What happens the hour a page is edited?
- How do you catch an answer that sounds right and cites the wrong page?

</details>

<details><summary>Reference answer</summary>

Chunk pages on headings, not on a fixed 512-token knife, and keep the heading path in the chunk metadata. Embed chunks with one embedding model and store them in an approximate nearest-neighbor index plus a lexical index, because product codes and error strings fail pure dense search. On a question, rewrite nothing on the first version; retrieve top 20 hybrid hits, rerank with a cross-encoder to 5, and prompt the generator to answer only from those chunks and to quote the chunk id.

Freshness is a queue: a page edit deletes the old chunk ids and inserts the new ones. Do not rebuild the index nightly. Eval is a frozen set of questions with the page that should have been cited. Track recall of that page at 5, the rate of answers with no citation, and a human grade on whether the citation actually supports the sentence. The failure you design for is a confident answer when retrieval missed. The fallback is "I cannot find this" rather than a guess.

#### Review criteria

- Chunking keeps the heading path.
- Hybrid lexical and dense retrieval.
- Reranker before the generator.
- Citations are required, and a miss says so.
- Eval checks that the citation supports the claim.

</details>
