# A fine-tune plan for a support model

**Medium** · finetune · [Practice online](https://aileak.zip/practice/finetune-plan)

Support tickets for one product should be drafted by a model. You have 20,000 past tickets with the agent's final reply. Design the fine-tune: data, objective, what you refuse to train on, and how you decide it worked.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Why is a random split of the 20,000 a bad eval?
- What should not be in the weights?
- Which actions stay with a person?

</details>

<details><summary>Reference answer</summary>

Filter hard. Drop tickets where the reply apologizes for a bug you have since fixed, where the agent pasted a password, and where the customer was abusive and the reply mirrored it. Deduplicate near-copies. The remaining pairs are (ticket, reply), but the prompt also gets the current help-center article ids so the model is not forced to memorize a policy that will change. That argues for a small fine-tune plus retrieval, not a fine-tune that bakes the policy into the weights.

Train with a normal next-token loss on the reply only, masking the prompt. Keep a base-model eval so you notice if the model forgot how to follow a simple format. The ship bar is a blind preference of the draft against the historical reply, on tickets from after the training cutoff, plus a safety pass that flags refunds and account deletion for a human. Do not train on the raw unfiltered dump because the model will learn the worst week of replies.

#### Review criteria

- Filter secrets, stale bugs, and toxic replies.
- Retrieval for policy that changes.
- Loss on the reply tokens only.
- Eval is time-split, not random-split.
- A human still owns refunds and deletions.

</details>
