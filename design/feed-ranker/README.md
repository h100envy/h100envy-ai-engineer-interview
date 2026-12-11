# A home-feed ranker

**Medium** · recommender · [Practice online](https://aileak.zip/practice/feed-ranker)

A feed shows 20 items. You have clicks, dwell, hides, and follows. Design the ranker from logging through the model to the metric you would not ship without.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- Why is a click log alone not a training set?
- Where does diversity get enforced?
- What would make you roll the experiment back?

</details>

<details><summary>Reference answer</summary>

Log the impression, not just the click, or you cannot train on what was seen and skipped. Features split into item (age, author, topic), user (recent topics, hides), and cross (have they followed this author). A two-tower model retrieves a few hundred candidates. A small gradient-boosted or MLP ranker orders them with the impression log as training rows.

The label is not raw clicks. A click with a two-second bounce is a weak negative. A hide is a hard negative and should be upweighted. The metric you refuse to ship without is not click-through. It is a session-level measure: time spent on items that were not hidden, plus a diversity constraint so one author cannot fill the 20 slots. Offline, replay logged impressions with an inverse-propensity weight if the previous ranker was not random. Online, a 5% experiment for a week, and a guardrail on hides and on unfollows.

#### Review criteria

- Train on impressions, not only clicks.
- Separate retrieval and ranking.
- Hides are stronger than skips.
- Guardrail on hides, not only on clicks.
- Say how exploration bias is handled.

</details>
