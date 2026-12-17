# RSI research observatory

A machine-readable list of self-improving AI systems, and a scanner that looks for new ones.

- **`systems.json`**: 25 systems with authors, dates, what they change, what stays fixed, how changes are chosen, whether the improver itself was tested, results, limits, and the exact code version. Every result is the authors' own claim. "Null" means not recorded yet, not absent from the paper.
- **`snapshots/`**: dated copies, never overwritten. `found_*.json` holds leads from a scan. **Nobody has read those leads.** The first scan found 362.
- **`notes.py`**: the hand-checked notes, with page numbers. `build.py` joins them with arXiv, Crossref and GitHub records.
- **`discover.py`**: searches arXiv, Hugging Face Papers, GitHub, OpenReview, Crossref and Semantic Scholar for the last 30 days. A source that fails is recorded as failed.
- **`checks/check_artifacts.py`**: exact checks of objects published by FunSearch and AlphaEvolve ([results](../competitors/REPRODUCTION_MATRIX.md)).

**Known gaps:** in the first scan Semantic Scholar refused seven of eight searches. arXiv is searched for exact phrases, and four of the eight phrases found nothing. Peer review is marked "not confirmed" unless the record shows a journal or the authors state an acceptance. University pages, company blogs and leaderboards are not scanned.
