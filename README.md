# A virtual screening pipeline with per-run provenance and internal negative controls

A reusable virtual screening pipeline in which every reported figure resolves to
the run that produced it. Each run writes a timestamped manifest carrying the
hashes of the scripts, the configuration and the inputs. Calibrated on
acetylcholinesterase and caspase-3 using DUD-E and LIT-PCBA reference sets, with
composition-matched negative controls and a declared detection floor.

## Design principle

**Reference datasets are not versioned; checksums and verdicts are.** A public
reference set can be re-downloaded from its upstream source at a pinned commit;
a manifest and a verdict cannot be re-derived once lost. The repository
therefore tracks `MANIFESTE.json`, `CHECKSUMS.sha256`, `verdict.json`,
`provenance.json`, `rapport.json` and `metriques.json`, and excludes the bulk
inputs and intermediate outputs they describe. Third-party sources are pinned by
commit hash, not by branch or tag, so that a reader can obtain byte-identical
inputs and verify them against the recorded checksums.

A failed verdict is delivered and versioned on the same footing as a successful
one.

## Repository layout

| Path | Contents |
|---|---|
| `src/criblage/` | The package: target and ligand preparation, filtering, docking, rescoring, consensus, validation, plus `manifeste.py` and `provenance.py` |
| `scripts/` | Numbered pipeline stages, run in order, and the verification and declaration tools |
| `protocoles/` | Per-stage protocols, each with its frozen parameter file (`.gel.json`) and that file's checksum (`.sha256`) |
| `config/` | Configuration, including the substructure patterns used for motif counting |
| `data/` | Reference-set manifests and checksums (the sets themselves are not tracked) |
| `resultats/` | Per-run verdicts, provenance records, reports and metrics |
| `env/` | Conda environment specification and resolved version lock |
| `journal/` | Run journal |

## Installation

Dependencies are installed by conda, not pip: several of them (RDKit, Open Babel,
AutoDock Vina) are binary packages that pip does not provide reliably.

```bash
conda env create -f env/environment.yml
conda activate criblage
pip install -e .
```

`pip install -e .` only makes the `criblage` package importable from `src/`; it
installs no scientific dependency. Requires Python >= 3.10; the recorded runs
were produced under 3.11.

`env/versions.lock` records the resolved versions of the environment actually
used. Install from it rather than from `environment.yml` if you need to
reproduce a recorded run exactly.

## Running the pipeline

Each stage is a standalone script under `scripts/`, run in numerical order:

```
00_acquerir_references.py   acquire and checksum the reference sets
01_preparer_cible.py        prepare the target
02_preparer_ligands.py      prepare the ligands
03_filtrer.py               filter
04_amarrer.py               dock
05_rescorer.py              rescore
07_valider.py               validate against the frozen protocol
08_valider_externe.py       external validation on third-party experimental data
```

The order of operations, the arguments and the stop conditions are documented in
`protocoles/00_succession.md`. Each validation stage is governed by a frozen
parameter file committed before the run, together with its checksum, so that the
parameters cannot be adjusted after the results are known.

### Verification and control tools

`eprouver_controles.py` and `eprouver_controles_3_et_4.py` exercise the internal
controls. `diagnostiquer_reproductibilite.py` reports on reproducibility.
`verifier_gel_08.py` and `verifier_historique_gel_08.py` check that a frozen
parameter file matches its checksum and that its history has not been rewritten.
`balayer_marge.py` sweeps the decision margin. `compter_motifs.py` counts
substructure patterns. `compter_champs_non_definis.py` counts undefined fields,
and `declarer_evaluation.py` emits the evaluation declaration.

## Provenance and third-party data

Third-party data used by this repository is **not redistributed here**. It is
referenced by its upstream repository, pinned to a specific commit, with the
checksums needed to verify a retrieved copy. See
[`PROVENANCE.md`](PROVENANCE.md) for the sources, their pinned commits and the
attribution notices their licences require.

## License

This repository is released under more than one licence, mapped per path in
[`REUSE.toml`](REUSE.toml) following the
[REUSE 3.3](https://reuse.software/spec-3.3/) specification. Full licence texts
are in [`LICENSES/`](LICENSES/).

| Content | Licence |
|---|---|
| Source code (`src/`, `scripts/`, `tests/`, `*.py`, `*.sh`) | MIT — see [`LICENSE`](LICENSE) |
| Data produced by this repository (verdicts, intervals, count tables, manifests, reports) | CC-BY-4.0 — see [`LICENSE-DATA`](LICENSE-DATA) |
| Documentation and protocols | CC-BY-4.0 |
| Repository metadata (`CITATION.cff`, `.zenodo.json`, `REUSE.toml`) | CC0-1.0 |

The `LICENSE` file at the repository root carries the MIT text so that GitHub's
automatic licence detection resolves to the code licence. It does **not**
override the per-path mapping above. Attribution obligations attaching to
third-party sources are set out in [`PROVENANCE.md`](PROVENANCE.md).

## Citation

See [`CITATION.cff`](CITATION.cff). Please cite the archived version DOI of the
release you used, not the repository URL.

## Use of AI tools

See [`DECLARATION_AI_USE.md`](DECLARATION_AI_USE.md), and `CLAUDE.md` for the
standing instructions given to the coding assistant.
