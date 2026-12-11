# Batch scoring versus live scoring

**Easy** · serving · [Practice online](https://aileak.zip/practice/batch-or-live)

A fraud model can run every hour on the day's transactions, or on each transaction as it arrives. The live path costs more. Design the choice, and the case for doing both.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Name a decision that has to be live.
- What does the hourly job catch that monitoring of latency will not?
- Where does a backfill run?

</details>

<details><summary>Reference answer</summary>

Live scoring is for decisions that cannot wait: block this payment or not. Batch scoring is for everything else: a morning list of accounts to review, a recompute after a feature fix, a backfill when the model changes. Doing only live means a bug in the feature code is scored into history with no cheap way to rewrite it. Doing only batch means the payment has already settled.

Use the same feature code on both paths. The hourly job is also your consistency check: sample transactions, score them live and in batch, and alert when the scores diverge past a tolerance. The expensive GPU or CPU pool is sized for the peak of live traffic. The batch job uses the leftover capacity, or a separate cheaper pool, and is allowed to lag.

#### Review criteria

- Live is for decisions that cannot wait.
- Batch is for backfill and review queues.
- One feature implementation.
- A diff between the two scores.
- Capacity is sized on the live peak.

</details>
