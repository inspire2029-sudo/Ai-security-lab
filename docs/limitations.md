# Limitations (read this before quoting any number from this repo)

1. **The model is a simulation.** `ailab/toy_llm.py` is rule-based. It models one weakness: obeying
   instructions found inside retrieved data. Real models are less predictable, in both directions.
2. **The attack set is small and written by the same person who wrote the defenses.** A 0% ASR here
   means "these known attacks are stopped", nothing more.
3. **Heuristic filters are bypassable.** Phrase lists and ratio thresholds are the weakest layer.
   They are here because their failure modes are easy to see and test.
4. **The retriever is TF-IDF, not embeddings.** Poisoning against embedding models behaves differently.
5. **Spotlighting here is a switch.** In a real model, marker-following is partial and must be measured.

## Next steps
- Add a backend for a real model you are allowed to test (implement the `LLMBackend` protocol in `ailab/rag.py`) and rerun the same suite.
- Add attacks from public benchmarks and compare ASR against this baseline.
- Replace TF-IDF with an embedding retriever and repeat lab 03.
