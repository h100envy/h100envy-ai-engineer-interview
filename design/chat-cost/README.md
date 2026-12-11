# The cost of one chat reply

**Easy** · serving · [Practice online](https://aileak.zip/practice/chat-cost)

Finance wants the cost of a single assistant reply. Design the estimate, and the two product choices that move it the most.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Why is an output token often the expensive one?
- What does a retry do to the average?
- Name two product choices, not two kernel flags.

</details>

<details><summary>Reference answer</summary>

Cost is tokens in, tokens out, and the hardware seconds those tokens occupied, divided by how many other requests shared the replica. Input tokens and output tokens are not the same price in practice: prefill and decode load the GPU differently, and decode dominates long answers. Add retrieval cost if a reply fans out to an embedding search, and add a moderation pass if you run one.

The two choices that move the bill are answer length and how often you call the large model at all. A router that sends easy questions to a small model, and a stop sequence that does not ramble, beat a week of kernel tuning. Publish cost per successful task, not cost per token, because a cheap wrong answer that gets retried is not cheap.

#### Review criteria

- Input and output are costed separately.
- Shared hardware is in the denominator.
- Retrieval and moderation are included.
- Length and model routing are the big levers.
- The unit is a successful task.

</details>
