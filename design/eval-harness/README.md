# An eval harness for a coding model

**Medium** · eval · [Practice online](https://aileak.zip/practice/eval-harness)

You are about to fine-tune a coding model. Design the eval you run before every checkpoint is allowed near a user. Include what is automatic, what is human, and what would be a false pass.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- What makes a unit test a false pass?
- What is the difference between pass@1 and pass@5 for this product?
- Who looks at the failures, and for what?

</details>

<details><summary>Reference answer</summary>

Keep a frozen hidden set that the training loop cannot see and that nobody pastes into a prompt while debugging. Tasks are functions with tests, not prose similarity. A pass is the tests passing in a sandbox with a timeout, not the model saying it is done.

Slice the set: short functions, multi-file edits, and tests that punish a solution which hardcodes the sample. Report pass@1, not only pass@k, because the product samples once. Track a regression against the previous checkpoint per slice, and block promotion on a drop in the hidden set even if the training loss fell.

Human review is a small weekly sample of failures, labeled as "wrong algorithm", "off-by-one", "did not follow the signature", or "sandbox flake". A false pass is a test that only checks the example in the prompt, or a metric that scores the comment text. Do not use perplexity as a ship gate.

#### Review criteria

- Hidden tests, not the prompt's example.
- pass@1, sliced by task type.
- A checkpoint can lose even if loss dropped.
- Humans label failure modes, they do not replace tests.
- Perplexity is not the gate.

</details>
