# A/B testing a prompt change

**Medium** · eval · [Practice online](https://aileak.zip/practice/prompt-ab)

You want to change the system prompt of a customer-facing assistant. Design the experiment. Include the unit of randomization, the metrics, and a way to notice that the new prompt is longer and therefore slower and more expensive.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Why not randomize each message?
- What would a 'quality win' still fail on?
- How do you catch a one-day novelty bump?

</details>

<details><summary>Reference answer</summary>

Randomize by user, not by request, so one person does not see two personalities in an hour. Keep the experiment at least a week if the traffic has a weekly shape. Primary metric: a task success label, either from a thumbs rating you trust or from whether the user had to re-ask. Guardrails: refusal rate on ordinary questions, safety-flag rate, time-to-first-token, and dollars per answer.

The new prompt is longer, so a win on quality that loses on p95 latency and on cost is not an automatic ship. Pre-register the call: ship only if success is not worse and latency and cost stay inside a bound you write down first. Log the prompt version on every request. When you stop the test, leave a holdout for a few days so you notice a novelty effect.

#### Review criteria

- Randomize by user.
- A success metric and a latency metric.
- Cost is a guardrail.
- The decision rule is written before the test.
- A short holdout after the call.

</details>
