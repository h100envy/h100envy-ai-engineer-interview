# A latency budget for a chat model

**Hard** · serving · [Practice online](https://aileak.zip/practice/serve-latency)

A 7B chat model must answer interactive traffic. The product wants a first token in 300 ms and a full short answer shortly after, on one 80GB GPU class machine per replica. Design the serving path and where the time goes.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Which phase is the 300 ms about?
- What resource runs out first under concurrency?
- What do you measure besides average latency?

</details>

<details><summary>Reference answer</summary>

Split the budget. Prefill is compute-bound on the prompt. Decode is memory-bound, one token at a time. A 300 ms first token means the prompt has to be prefilled, and the KV cache for that prompt allocated, inside that window. Cap prompt length in the product, or truncate retrieved context before it reaches the model.

Continuous batching: new requests join at token boundaries instead of waiting for the longest sequence in a static batch. Quantize weights to 8-bit or 4-bit if quality holds on your eval, because decode traffic is bytes moved per token. Keep the KV cache in the memory budget explicitly: layers × heads × dim × 2 × bytes × concurrent sequences × max length. When the cache is full, queue, do not swap blindly.

Speculative decoding is optional and only if you have a draft model that agrees often enough to pay for itself. The number you publish internally is p50 and p95 time-to-first-token and time-per-output-token, at the concurrency you actually sell.

#### Review criteria

- Separate prefill and decode.
- A number for the KV cache, not a hope.
- Continuous batching.
- A queue when memory is full.
- p95 time-to-first-token is the product metric.

</details>
