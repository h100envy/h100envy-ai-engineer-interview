# A quality incident, not an outage

**Medium** · monitoring · [Practice online](https://aileak.zip/practice/quality-incident)

Error rates are flat. Users say the assistant started giving shorter, less useful answers after a deploy. Design the response.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- What do you freeze?
- Which settings do you compare first?
- When is the incident allowed to close?

</details>

<details><summary>Reference answer</summary>

Treat it as an incident with an owner, even though the process is up. Freeze further prompt and model deploys. Compare the deploy's prompt, model version, decoding settings, and retrieval index against the previous hour. A temperature change or a max-token cut is a more likely culprit than a mysterious weight update, and it is faster to check.

Pull a sample of complaints and the requests that preceded them. Run the standing eval at the old configuration and the new one on the same items. If the eval does not move and the users are still right, the eval is missing the failure and you add those complaints to it before you close the incident.

Roll back the configuration if the eval or the sample confirms the drop. Write the cause in one paragraph. An incident you cannot explain is an incident you will repeat, so the close condition is a cause, not only a green graph.

#### Review criteria

- Someone owns it.
- Diff the configuration, not only the weights.
- Same items, old and new.
- A miss by the eval becomes a new eval item.
- Close on a cause, after rollback if needed.

</details>
