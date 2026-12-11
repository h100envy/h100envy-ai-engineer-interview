# When speculative decoding pays

**Hard** · serving · [Practice online](https://aileak.zip/practice/speculative)

Someone proposes a draft model to speed up decoding. Design the condition under which you turn it on, and the condition under which you turn it off.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- What number decides on versus off?
- When does the draft add latency?
- Why might a batch of concurrent users change the answer?

</details>

<details><summary>Reference answer</summary>

Speculative decoding drafts several tokens with a small model and checks them in one pass of the large model. It wins when the draft is usually right, because the large model then advances several tokens per memory-bound step. It loses when the draft is usually wrong, because you paid for the draft and still generated one token, and you may have hurt the batch.

Measure the acceptance rate on your real prompts, not on a demo sentence. Turn it on only for the slices where the acceptance rate is high enough that wall-clock per token fell, at the concurrency you serve. Turn it off for long prompts that are prefill-bound, for slices where the draft systematically diverges (a language it was not trained on, a tool-call format), and whenever the GPU is already full of a batch that does not have room for the extra verify work.

Keep a flag. The default is off until the measurement exists.

#### Review criteria

- Acceptance rate on real prompts.
- A wall-clock comparison, not a token-count story.
- Off when the request is prefill-bound.
- Off on slices the draft does not speak.
- Default off until measured.

</details>
