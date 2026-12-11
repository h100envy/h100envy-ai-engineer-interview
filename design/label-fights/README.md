# When two raters disagree

**Medium** · data · [Practice online](https://aileak.zip/practice/label-fights)

You are collecting preference labels on model answers. Raters disagree often. Design the labeling process so a disagreement is information, not noise you average away blindly.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- What do you train on?
- What do you do with the items raters split on?
- How do you tell a bad guideline from a hard task?

</details>

<details><summary>Reference answer</summary>

Write a guideline with examples of the disagreements you already expect: factual error versus tone, refusal versus over-refusal, partial answer versus concise answer. Raters label against that guideline, not against personal taste. Every item gets two raters. Agreement is not the goal on every item. On disagreement, a third rater sees both labels and the guideline, not the raters' names.

Report agreement by slice. If raters agree on tone and fight on factuality, your model-quality problem is factuality and your guideline is fine. If they fight everywhere, the guideline is the bug. Do not train on the mean of two opposed preferences. Train on the items where two raters match, and keep the disputed set as an eval of hard cases. Pay for the third review. A cheap label of a fight is worse than no label.

#### Review criteria

- A written guideline with examples.
- Two raters, and a third on a fight.
- Agreement is reported by slice.
- Disputed items are an eval, not averaged into the loss.
- The guideline is fixed when the fights are about the guideline.

</details>
