# Features for an online ranker

**Medium** · ranker · [Practice online](https://aileak.zip/practice/feature-store)

A ranker needs features at request time that were computed yesterday in a warehouse and features computed from the last ten minutes of clicks. Design the join so the training rows and the serving rows mean the same thing.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- How does leakage sneak into a click-count feature?
- What do you store at request time?
- Why is a nightly snapshot not enough?

</details>

<details><summary>Reference answer</summary>

Give every feature a name, a version, and a timestamp of the event it describes. Training builds a row by asking "what would serving have known at impression time", not "what do we know now". That means yesterday's batch features are read as of the impression, and the ten-minute click counts are computed from a log that stops at the impression. Serving reads the same feature views: a batch table refreshed hourly and a streaming counter.

The bug you are designing out is training on a feature that includes the click you are trying to predict. Point-in-time joins, or an explicit "features available at t" API, are the fix. Log the feature vector you actually scored, and train on that log when you can, so the offline row and the online row are the same bytes.

#### Review criteria

- Point-in-time correctness.
- Batch features and streaming features are both named.
- The label is not inside a feature.
- Serving and training read the same view.
- Log the vector you scored.

</details>
