# A moderation classifier in front of a model

**Medium** · safety · [Practice online](https://aileak.zip/practice/moderation)

User text reaches a generative model. Some of it is ordinary, some is a request you will not fulfill, some is an attack on the prompt. Design the filter and how it fails.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Why is one probability not enough?
- What happens when the classifier service times out?
- How do you notice the threshold is wrong?

</details>

<details><summary>Reference answer</summary>

Two different jobs. A classifier for disallowed content, trained on labeled requests, runs before the generator and again on the output. A separate, cheaper check looks for prompt-injection patterns and for attempts to override the system instructions. Do not pretend one score does both.

Thresholds are per category, because "refuse a violent request" and "refuse a jailbreak" have different costs of a false positive. A false positive on a coding question is a product bug. Log the category, the score, and whether a human later overturned it. Review a sample of both accepts and rejects every week, or the threshold will drift as users change how they write.

When the classifier is down, fail closed for the categories you promised to block and fail open only for categories you have explicitly marked as best-effort. Say that in the design. A silent fail-open is how the filter becomes decoration.

#### Review criteria

- Separate content policy from prompt injection.
- Per-category thresholds.
- A review sample of both sides.
- An explicit fail-open or fail-closed choice.
- Output is checked, not only input.

</details>
