# Optional Extension: Parameter-Efficient Fine-Tuning

**Purpose:** understand the engineering and governance decisions in low-rank adaptation (LoRA), not produce an operational malware model. **Estimated time:** 2-4 hours beyond the core course. **Hardware:** 16 GB RAM minimum; a CUDA-capable GPU is strongly recommended for practical training.

## Start safely

```bash
docker compose --profile optional-lora run --rm lora
```

The command only verifies dependencies. Before any model download, students submit a one-page plan specifying the model licence, data provenance, privacy review, compute/carbon budget, intended use, evaluation set, misuse cases, and rollback path.

## Exercise

1. Create 30-50 synthetic input/output pairs that translate fictional network alerts into a fixed JSON schema. Include ambiguous and abstention cases.
2. Split by scenario family, not random row, to reduce near-duplicate leakage.
3. Select a small institution-approved causal language model. Record model name, revision hash, licence, source URL, and checksums.
4. Train a LoRA adapter with a fixed seed and a strict compute/time cap. Never train on real case evidence or malware content.
5. Compare the base model and adapter on schema validity, evidence citation, abstention, hallucination, prompt-injection resistance, latency, and energy proxy (runtime plus hardware).
6. Package only the adapter, configuration, data card, model card, and evaluation report when licence terms permit.

## Stop/go criteria

Stop if provenance is unclear, the model licence is incompatible, outputs reproduce training strings, the adapter reduces abstention, or the evaluation cannot distinguish evidence from generated content. Fine-tuning changes behavior; it does not supply authorization, factuality, or prompt-injection immunity.

