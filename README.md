![AI Engineer Interview — 40 coding problems and 20 system designs](assets/interview.svg)

# AI Engineer Interview

Implement attention from scratch, work out how many requests fit in a KV cache, or defend a retrieval design for a wiki that changes every day. This collection pairs 40 runnable Python problems with 20 open-ended design rounds from [AI Leak Practice](https://aileak.zip/practice).

[![Follow h100envy on X](https://img.shields.io/badge/Follow-%40h100envy-161b22?logo=x)](https://x.com/h100envy) · [Coding index](#coding-problems) · [Design index](#system-design) · [Interviewer skill](SKILL.md)

## Try a round

| If you have | Start here | What to check |
| --- | --- | --- |
| 10 minutes | [Stable softmax](coding/stable-softmax/) | Can you explain why shifting every logit preserves the probabilities? |
| 25 minutes | [Scaled attention](coding/scaled-attention/) | Trace one query from scores to a weighted sum. |
| 30 minutes | [RAG over an internal wiki](design/rag-internal/) | How quickly does a corrected policy replace a stale citation? |
| 45 minutes | [KV cache budget](design/kv-budget/) | Turn the memory budget into an admission decision. |

## Run the coding solutions

From the repository root, use Python 3. No dependencies or API keys are required.

```bash
printf '3\n1 2 3\n' | python3 coding/stable-softmax/solution.py
# 0.090031 0.244728 0.665241
python3 check.py stable-softmax
python3 check.py
```

Each problem includes a prompt, constraints, a sample, hints and a collapsed editorial. To practise independently, save your attempt in a separate file and pass it the same sample input. Design rounds include a worked response and the source rubric.

## Interview with Claude Code or Grok

Open the repository in Claude Code and ask it to follow `SKILL.md`. In Grok, attach the skill and the Markdown file for your chosen problem. Start with this prompt:

> Interview me on RAG over an internal wiki. Give me the brief, wait for my design, then challenge my freshness guarantees. Save the reference answer until the debrief.

## Coding problems

| Problem | Topic | Difficulty |
| --- | --- | --- |
| [Stable softmax](coding/stable-softmax/) | softmax | Easy |
| [Cross-entropy of one label](coding/cross-entropy/) | loss | Easy |
| [One SGD step of a tiny MLP](coding/mlp-one-step/) | backprop | Hard |
| [Scaled dot-product attention](coding/scaled-attention/) | attention | Medium |
| [Two heads, no output projection](coding/two-head-attention/) | attention | Hard |
| [Layer norm without affine](coding/layer-norm/) | norm | Easy |
| [Sinusoidal position codes](coding/sinusoid-pe/) | positions | Medium |
| [Rotate one RoPE pair](coding/rope-pair/) | rope | Medium |
| [One BPE merge pass](coding/bpe-merge/) | tokenizers | Medium |
| [One k-means step in one dimension](coding/kmeans-1d/) | clustering | Medium |
| [k nearest labels](coding/knn-label/) | knn | Easy |
| [One step of logistic regression](coding/logreg-step/) | logistic | Medium |
| [One Adam update](coding/adam-step/) | optim | Medium |
| [LoRA forward](coding/lora-forward/) | lora | Medium |
| [Beam search on a score table](coding/beam-search/) | decoding | Hard |
| [How many tokens top-p keeps](coding/top-p-count/) | sampling | Easy |
| [Cosine of two embeddings](coding/cosine-pair/) | retrieval | Easy |
| [Brute-force nearest vector](coding/tiny-index/) | retrieval | Easy |
| [Precision, recall, and F1](coding/class-metrics/) | metrics | Easy |
| [AUC from a handful of scores](coding/roc-auc/) | metrics | Medium |
| [Naive conv2d, no padding](coding/conv2d-naive/) | conv | Medium |
| [Perplexity of a token sequence](coding/perplexity/) | eval | Easy |
| [Inverted dropout with a fixed generator](coding/dropout-mask/) | dropout | Medium |
| [Softmax with a padding mask](coding/pad-softmax/) | attention | Medium |
| [Append one token to a KV cache](coding/kv-append/) | kv-cache | Hard |
| [k-th largest logit](coding/kth-logit/) | heaps | Easy |
| [Cheapest hop path](coding/hop-cost/) | graphs | Medium |
| [Pack a GPU batch](coding/batch-knapsack/) | dp | Medium |
| [Longest strictly rising trace](coding/rising-trace/) | dp | Medium |
| [First bucket that can hold it](coding/first-fit-bucket/) | search | Easy |
| [A balanced tool-call trace](coding/bracket-trace/) | stacks | Easy |
| [How many replica groups](coding/replica-groups/) | union-find | Easy |
| [Shortest path across a mask](coding/maze-hops/) | graphs | Medium |
| [Fewest coins for a context bill](coding/token-coins/) | dp | Medium |
| [Edits between two prompts](coding/prompt-edits/) | dp | Medium |
| [Merge overlapping windows](coding/merge-windows/) | intervals | Easy |
| [Range sums on a prefix array](coding/prefix-ranges/) | prefix | Easy |
| [Next strictly hotter score](coding/next-hotter/) | stacks | Easy |
| [A safe order for training jobs](coding/job-order/) | graphs | Medium |
| [Non-adjacent memory slots](coding/memory-slots/) | dp | Easy |

## System design

| Round | Topic | Difficulty |
| --- | --- | --- |
| [RAG over an internal wiki](design/rag-internal/) | rag | Medium |
| [A home-feed ranker](design/feed-ranker/) | recommender | Medium |
| [A latency budget for a chat model](design/serve-latency/) | serving | Hard |
| [An eval harness for a coding model](design/eval-harness/) | eval | Medium |
| [A fine-tune plan for a support model](design/finetune-plan/) | finetune | Medium |
| [An index for ten million chunks](design/ann-10m/) | retrieval | Hard |
| [Features for an online ranker](design/feature-store/) | ranker | Medium |
| [A moderation classifier in front of a model](design/moderation/) | safety | Medium |
| [Batch scoring versus live scoring](design/batch-or-live/) | serving | Easy |
| [Planning KV-cache memory](design/kv-budget/) | serving | Hard |
| [When two raters disagree](design/label-fights/) | data | Medium |
| [A/B testing a prompt change](design/prompt-ab/) | eval | Medium |
| [The cost of one chat reply](design/chat-cost/) | serving | Easy |
| [Guardrails for a tool-using agent](design/tool-agent/) | agents | Hard |
| [Retrieval in more than one language](design/multi-retrieve/) | retrieval | Medium |
| [Noticing that quality drifted](design/drift/) | monitoring | Medium |
| [When speculative decoding pays](design/speculative/) | serving | Hard |
| [Deduplicating text before a pretrain](design/dedup-pretrain/) | data | Medium |
| [Personalization without hoarding the user](design/private-personal/) | privacy | Hard |
| [A quality incident, not an outage](design/quality-incident/) | monitoring | Medium |
