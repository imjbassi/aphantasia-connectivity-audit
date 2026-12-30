# Reduced Frontoparietal-Visual Connectivity in Aphantasia: An Audit of the Imaging Evidence and Its Citation Record

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24415812.svg)](https://doi.org/10.5281/zenodo.24415812)

Archived: v1.0.0, concept DOI 10.5281/zenodo.24415812, version DOI 10.5281/zenodo.24415813.

Data and code accompanying the manuscript. Author: Jaiveer Bassi. Developed during the
Stanford Undergraduate Research Fellowship, with topic guidance and feedback from a mentor.

This repository contains the extraction sheet, the citation-coding sheet, and the scripts used to
compute the power figures, verify the extracted values against source papers, and build the
bibliography. No new empirical data were collected.

## Contents

```
data/
  extraction_studies.csv       one row per study: sampling, group definition, safeguards, data sharing
  extraction_connectivity.csv  one row per connectivity analysis: state, seed/target, N, result, correction
  citation_coding.csv          coded citing sentences for the sources checked against full text
scripts/
  make_figs.py                 computes Figure 1 (power); draws Figure 2 from the manuscript aggregate (see caveat)
  verify.py                    token screening for 10 source keys (9 extraction studies + Jin 2024 review)
  download_corpus.py           downloads open-access sources (Europe PMC XML, PDFs)
  resolve_refs.py              resolves DOIs via Europe PMC / Crossref
  build_bib.py                 builds refs.bib from Crossref metadata
  requirements.txt             pinned Python dependencies for the scripts
```

## Status of the data

The `verified_against` column records, for each row, whether the value was checked against the
full text, a preprint version, the abstract only, or not at all. At the time of deposition:

- 16 of the 19 studies were checked against a full text: 9 in the version of record
  (Boere 2025; Dupont 2024; Kay 2022; Keogh & Pearson 2018 and 2020; Liu 2025; Milton 2021;
  Monzel 2024; Montabes de la Cruz 2024) and 7 in a preprint or reviewed-preprint version
  (Chang 2025; Megla 2025; Noble 2026; Takamura 2026; Tian 2025; Wicken 2021; Wu & Yu 2026);
- 1 was checked in abstract only (Keogh & Pearson 2024);
- 2 could not be retrieved (Zeman et al. 2010; Fulford et al. 2018).

Rows that could not be checked are reproduced from published abstracts and are flagged so that
anyone reusing the sheet knows their status. Where a value was taken from a preprint rather than
the version of record, the `verified_against` column says so, because the two can differ.

`citation_coding.csv` covers the citing sources for which the citing passage could be retrieved
and checked (Milton 2021, Liu 2025, Boere 2025, Megla 2025) plus two marked as not retrievable
(Wu & Yu 2026; Jin 2024). The aggregate counts in Table 5 of the manuscript also include four
further sources that are not in this sheet; completing those rows is outstanding work.

## Figure 2 and the citation-coding sheet

`scripts/make_figs.py` computes Figure 1 from the power calculation below. Figure 2 is
different: its bars are a **hard-coded transcription of the manuscript's aggregate coding**
(10 citing sources in the comparison-group panel; 10–15 scholarly sources in the feature
panel), not a computation from `data/citation_coding.csv`. The committed sheet has 6 rows:
4 usable codings (Milton et al. 2021 [own study], Liu et al. 2025, Boere et al. 2025,
Megla et al. 2025) and 2 rows whose citing passage was marked not retrievable (Wu & Yu 2026;
Jin et al. 2024). Excluding Milton's own study, that leaves three usable codings of citing
sources and at most five of the ten citing sources in the aggregate represented in the sheet
(three usable plus two not retrievable), so at least five of the ten sources are not in the
repository at all. Some aggregate counts also do not match the usable committed rows (e.g.
"omits the comparison group" is 4 in the aggregate but 2 among the usable coded rows).

The script prints a coverage warning and stamps Figure 2 with a provenance note saying that
the bars are a manuscript aggregate, not a recomputation; it does not invent the missing
rows. Completing the missing codings is outstanding work. Until then, Figure 2 should be
described as a manuscript-reported aggregate, not as a reproducible output of the committed
data.

## Reproducing the figures

```bash
python -m pip install -r scripts/requirements.txt
python scripts/make_figs.py      # writes figs/fig1_power.{pdf,png} and figs/fig2_citation.{pdf,png}
```

The generated `figs/` directory is not committed; regenerate it with the command above
(`--outdir` selects a different output directory).

The power calculations use a two-sample t-test with two-sided alpha = .05 and the noncentral t
distribution. The values printed to stdout should match Table 4 of the manuscript
(1.32, 1.06, 0.99, 0.68). Power for the two-sided test sums both noncentral-t tails, so power
at d = 0 is alpha.

## Verification

`scripts/verify.py` downloads nothing and needs the source texts in a `pdfs/` directory, which
`scripts/download_corpus.py` populates for open-access items (`--pdf-dir` selects another
directory). It checks **10 source keys, not all 19 studies**: nine of the 19 studies in
`data/extraction_studies.csv` (Keogh & Pearson 2018 and 2020; Milton 2021; Kay 2022; Dupont
2024; Monzel 2024; Liu 2025; Megla 2025; Boere 2025) plus the Jin et al. (2024) review, which
is not an extraction-sheet row. The other ten extraction studies (Zeman 2010; Fulford 2018;
Wicken 2021; Keogh & Pearson 2024; Montabes de la Cruz 2024; Tian 2025; Chang 2025; Takamura
2026; Wu & Yu 2026; Noble 2026) have no token checks here. For each covered key it prints
whether the tokens for each claimed value appear in the retrieved text. It is a screening
tool: token presence does not establish that a value was interpreted correctly, which is why
the manuscript reports row-by-row outcomes in Appendix C.

## Tests

```bash
python -m pip install -r requirements-test.txt   # scripts requirements + pytest
python -m pytest -q
```

The offline suite checks the power values against Table 4, the two-sided power convention,
Figure 1/Figure 2 generation and the provenance warning for the hard-coded Figure 2
aggregate, the citation-coding coverage parsing, and the token-screening logic and 10-key
scope of `verify.py`. CI (`.github/workflows/ci.yml`) runs it on every push; no downloaded
sources or network access are needed.

## Licence

- Data (`data/*.csv`), the OSF registration, and the documentation: CC BY 4.0, see
  [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0).
- Code (`scripts/*`): MIT, see [`LICENSE`](LICENSE).

See [`LICENSING.md`](LICENSING.md) for the per-path table. `CITATION.cff` is a dataset
record and declares CC BY 4.0; its message states that the scripts are MIT. `RELEASE_NOTES.md`
uses the same split.

## Citation

Bassi, J. (2026). *Reduced Frontoparietal-Visual Connectivity in Aphantasia: An Audit of the
Imaging Evidence and Its Citation Record*. Preprint, ResearchGate. https://doi.org/10.13140/RG.2.2.11061.64485
