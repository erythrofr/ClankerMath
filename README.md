# ClankerMath

An open notebook for AI-assisted mathematical exploration: reproducible stochastic ideation, explicit conjectures, proofs, counterexamples and failed experiments.

**The Tarot Protocol** is a working name for procedural conceptual noise, not divination and not a proof technique. A seeded Python program combines vocabulary from mathematics and unrelated domains into unexpected phrases. A research agent may interpret or reject them. The mathematics must stand without the phrase.

## Start here

- [Protocol](PROTOCOL.md) — targeted and open-ended modes; native ideas frozen before a targeted draw; selection and verification.
- [AGENTS.md](AGENTS.md) — instructions for future research agents.
- [Generator](tools/tarot_quantique.py) — original French dictionary-based implementation.
- [Results and review guide](research/README.md) — selected worked examples and limitations.
- [Historical cycle index](research/vacuum/INDEX.md) — the original pilot's 358 reported cycles, with links to imported evidence when available.
- [Provenance](PROVENANCE.md) — source snapshot and import scope.

## What has been established?

The dictionary-based Tarot Vacuum pilot, as recorded on 10 December 2026, reports 358 completed cycles and 2,506 cards, **zero novel final KEEPs and zero jackpot candidates**. It contains scoped mathematical results, rediscoveries, counterexamples and tools. These counts are historical records, not an independent audit. The method has not yet been shown to outperform unassisted LLM ideation at matched cost. No claim to a breakthrough or a proof of a major open problem is made.

This repository invites critical mathematical review: are the statements correct, are any nontrivial, what is already known, and does the random intervention help more than a native baseline? Negative and null results are welcome.

## Quick start

```bash
python tools/tarot_quantique.py --seed 20261210358 -n 7
```

The generated sentences are prompts, not scientific assertions. See the protocol before running an actual research cycle. New work should be self-contained in `research/`, with raw draws, preregistration, exact evidence, and a scoped verdict.

The initial public import is selective; the historical index is not equivalent to a full evidence archive. Original research was conducted in a separate private workspace. Public files are curated to contain mathematical material rather than personal or operational context.
