# Tarot Protocol — dictionary-based reference

Status: experimental methodology, not validated as superior to unaided LLM research. Based on the 26 November 2026 Tarot Vacuum contract and the targeted Native Freeze rule from the original research core. The public adaptation below explicitly permits rejecting the draw. This is not a literal tarot deck, divination, or quantum computation.

## 1. What the generator does

The original Python 3.9+ standard-library implementation is [tools/tarot_quantique.py](tools/tarot_quantique.py). It uses editable French dictionaries of nouns (singular, plural, gender), adjectives, operations and verbs. Every card has a mathematical anchor. Other concepts come from physics, geology, biology, computer science, abstract vocabulary and an intentionally absurd category. It samples three distinct adjectives and one of eleven sentence templates. Default chaos = 0.25 (probability of selecting the absurd category for the third concept when eligible; not a guarantee that an absurd word appears in the final sentence). Some templates use only two concepts. The phrases are deliberately not assertions.

Use an explicit integer seed chosen before the draw, without looking for a pleasing result. Default: seven cards, one draw, at most three candidate associations, at most one bounded initial probe. Record the command, seed, Python version, generator version/hash and verbatim output. The generator is deterministic for the same version/runtime and parameters. Do not have the LLM invent cards or secretly redraw. If no Python execution is possible, record DRAW_NOT_EXECUTED; do not pretend otherwise.

```bash
python tools/tarot_quantique.py --seed 20261210358 -n 7
```

## 2. Choose a mode before seeing any card

### A. Targeted exploration (existing question)

1. Establish the question, current evidence, known failures, bottleneck and budget. If this follows an experiment, archive its evidence and scoped verdict first.
2. **Native Freeze:** before drawing or reading cards, write down the hypotheses and next steps the agent would choose without Tarot. For each: mechanism, prediction, observable, minimal test, falsifier, assumptions and cost. Mark ORIGIN=NATIVE_POST_RESULT (or NATIVE_PRE_DRAW for a fresh question). Persist this as a separate dated file. Do not revise it retroactively.
3. Execute the seeded generator, and preserve the raw cards in order.
4. Interpret the cards as possible changes of representation, operations, constraints, counterexamples or cross-domain mechanisms. Freeze the interpretations before new prior-art searches. Mark genuinely card-derived proposals ORIGIN=TAROT_DERIVED.
5. Compare the native and card-derived candidates on their actual merits. **The agent is free to follow the native idea, the Tarot idea, combine them (MIXED, with explicit delta), or reject both.** The draw is not an instruction to force an analogy. Record what changed, why, and which options were discarded. A native idea that happens to resemble a card is not a Tarot discovery.

### B. Vacuum (open-ended exploration)

No problem or result is imposed. Choose mode, seed, budget and any explicit domain restriction in advance. Draw first, then freely associate mathematical objects with the phrases. Do not force them all into the same familiar domain. Record associations and rejected cards before new web research. There is no pre-existing native hypothesis to freeze in the historical de novo Vacuum procedure; do not falsely describe it as a targeted cycle. For a controlled comparison, run a separate unexposed native arm under the same budget.

## 3. Shared scientific pipeline

Association freeze → mechanism-level deduplication → hostile prior art → material mutation → formalization → preregistration → cheap kill → audit → sediment.

- Deduplicate by mathematical mechanism, not name. Do not recycle a failed conjecture without changing a testable assumption.
- Search for the closest known result, synonyms, strong baselines and existing counterexamples. Record queries, links, what was actually read and unresolved gaps. Absence of a search hit is not evidence of novelty.
- Translate useful analogies into objects, assumptions and a precise statement. An analogy with no mathematical prediction can be discarded. Do not treat the generator's wording as definitions.
- Freeze the statement, predicted observable, metric, baseline, success/failure threshold, test cases and budget before execution. Prefer exact reasoning, symbolic proof, counterexample or a small reproducible CPU probe. No moving gates after observing data.
- Attempt to refute the candidate, including boundary cases. A finite experiment is not a universal proof. A proof establishes only what its assumptions permit. Separate validity, novelty, transfer and origin.
- Preserve all material outcomes, including rediscoveries, negative results, failed scripts and blocked work. State whether review was independent or self-audit; do not fabricate results, runs or citations.

## 4. Decision labels

PROPOSAL_ONLY / DESIGN_ONLY; REDISCOVERY / MERGE; KILL_DUPE; NEGATIVE_SCOPED; INVALID_TECHNICAL; NOT_EVALUATED; BLOCKED; KEEP_EXPLORATORY; POSITIVE_SCOPED; JACKPOT_CANDIDATE. Novelty NOT_ESTABLISHED is not the same as invalidity. A jackpot candidate requires further review, not a discovery badge.

## 5. Evaluating the method itself

The historical Vacuum pilot is not a randomized comparison and reported zero novel final KEEPs. To test the method, preregister a set of held-out tasks and equal total budgets (model, tokens, tool calls, wall time and compute). Compare native ideation, dictionary Tarot, and optionally a neutral random-word or evolutionary control. Preserve every candidate and draw. Use blinded independent mathematical evaluation, frozen criteria and deduplication; measure verified useful results, new mechanisms, novelty, negative information and total cost. Report null results and uncertainty. The optional control arms are proposed here, not claimed to have been run.

## 6. Public record

Each cycle has its own directory with native freeze when applicable, raw draw, association/selection, prior-art ledger, preregistration, proof or counterexample, code, output, audit and terminal digest. Existing imported files may follow the historical naming convention. Never silently rewrite history. A new experiment may not claim attribution to an older draw without evidence. See [AGENTS.md](AGENTS.md).

Use the [cycle record template](templates/CYCLE.md) to record new work. It is a public template, not an alleged historical run.
