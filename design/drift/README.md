# Noticing that quality drifted

**Medium** · monitoring · [Practice online](https://aileak.zip/practice/drift)

A model has been live for a month. Nothing in the service is obviously down, but you suspect answers got worse. Design the monitor.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Why is the average the wrong only number?
- What do you store so you can blame a deploy?
- How do you tell a broken test from a broken model?

</details>

<details><summary>Reference answer</summary>

Pick a standing eval, a few hundred items, and run it on a schedule against the live prompt and the live retrieval index, not against last month's snapshot of the world. Alert on a drop, sliced by topic, not only on the average. Averages hide a single topic rotting.

Alongside that, monitor inputs: embedding of today's questions versus last month, the share of questions retrieval could not ground, the length of answers, and the rate of retries and downvotes. A shift in the questions is a different incident from a shift in the model. Log the model version, the index version, and the prompt version on every request so a drop can be tied to a deploy.

Do not wait for a human to feel it. Do read a sample when the alarm fires, because an eval can drop for a broken test as easily as for a broken model.

#### Review criteria

- A scheduled eval against the live system.
- Slice the drop.
- Separate a change in questions from a change in the model.
- Version every request.
- A person reads a sample when the alarm fires.

</details>
