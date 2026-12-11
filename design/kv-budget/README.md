# Planning KV-cache memory

**Hard** · serving · [Practice online](https://aileak.zip/practice/kv-budget)

You are putting a transformer in production. Explain how you would compute the KV-cache memory for a given concurrency, and what you do when a request would exceed it.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Which dimension doubles because of keys and values?
- When do you refuse a request?
- What does prefix caching actually save?

</details>

<details><summary>Reference answer</summary>

For one sequence, cache bytes are layers × kv_heads × head_dim × 2 (key and value) × bytes_per_element × sequence_length. Multiply by the number of sequences you intend to hold at once. A 7B-class model in 16-bit cache, long prompts, and a few dozen concurrent chats fills tens of gigabytes before you have counted the weights.

Set a max sequence length in the product and a max number of concurrent sequences per replica. Admission control rejects or queues a request whose reservation (prompt length plus max new tokens) does not fit in the remaining cache. Do not start a generate and then kill it halfway because the cache grew. Prefix caching helps when many prompts share a system prompt: store that prefix once and reference it.

Publish the formula next to the replica size so the next person can change concurrency without rediscovering it.

#### Review criteria

- A formula with layers, heads, dim, bytes, and length.
- A reservation before generate starts.
- A max length and a max concurrency.
- Shared prefixes are cached once.
- The formula is written down.

</details>
