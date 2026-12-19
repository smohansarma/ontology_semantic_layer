# 01-define-competency-questions — Frame the ontology around concrete questions the agent must answer and pinpoint ambiguous terms

## Preconditions

- A domain problem exists where an AI agent or multiple teams must answer questions over business data.

## Parameters

- `{domain-question}` — The primary question the agent or system must answer. (e.g. `Can I still return this?`)
- `{ambiguous-term}` — A domain word whose meaning varies across systems or teams. (e.g. `delivered`)

## Actions

1. Write down the concrete question(s) your system must answer first — e.g., `"{domain-question}"` (`[t=16:11]`). If the ontology cannot answer real questions, it is just a drawing.
2. Audit every key term in those questions and the policies behind them for ambiguity across systems or teams (e.g., `"{ambiguous-term}"` means left the building in the warehouse system vs. arrived at the doorstep in the courier system; `revenue` means different things to different departments; `30 days` could count from ordered, shipped, or delivered date).
3. Confirm whether a full semantic layer is warranted: if you have one agent and a small fixed set of questions, consider renaming a column, writing a database view, building a focused tool, or writing markdown instructions first. Introduce a shared ontology/semantic layer when multiple agents, teams, or systems share the same data and ambiguous definitions (`[t=35:50]`).

## Success criteria

A written list of target questions and disambiguated term definitions (including which system's date or sense is authoritative) exists before modeling begins.

## Caveats

Never rely on an LLM to guess which sense of a business term applies; meaning must be agreed on and written down explicitly (`[t=02:37]`, `[t=36:21]`).

## Evidence

- [t=16:25] ![frame](../references/frames/shot197.jpg) — "it helps to start with the questions our system has to answer... Ours is easy, can I still return this?"
- [t=2:32] ![frame](../references/frames/shot178.jpg) — "warehouse might call it delivered when it leaves the building. The courier calls it delivered when it's on your doorstep."
