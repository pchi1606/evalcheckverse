# evalcheckverse

**Trust the score only after you check the checker.**

One install brings in three core packages that audit AI evaluation. Two extras add cue and explanation checks. Each package answers one question. Each package keeps its own code, version, release record, and citation. This umbrella merges nothing.

## Install

```
pip install evalcheckverse
pip install "evalcheckverse[all]"
```

The plain install brings in benchtruthai, parseaudit, and detectaudit. The all option also brings in cueaudit and faithcheck-ai. This package needs Python 3.10 or later. Cueaudit supports Python 3.11 and 3.12, so on other versions pip skips cueaudit instead of failing the install. You can still install any one member on its own.

In R, for judgeaudit: `install.packages("judgeaudit")`

## The family

- **benchtruthai** (core): Do benchmark labels hold up when checked again? In its recheck of 109 records across three benchmark families, it flags 13 records. Five are core confirmed label errors. The rest are disputed or unresolved. [PyPI](https://pypi.org/project/benchtruthai/)
- **parseaudit** (core): Does parsed AI output keep meaning, sign, unit, and row? It rescores saved generations under stated extraction rules. [PyPI](https://pypi.org/project/parseaudit/)
- **detectaudit** (core): Does a detector verdict hold on data it has not seen? It audits detector scores for stability and flips. [PyPI](https://pypi.org/project/detectaudit/)
- **cueaudit** (extra): Do evaluation cues leak the answer? It screens test items for cues that give the answer away. [PyPI](https://pypi.org/project/cueaudit/)
- **faithcheck-ai** (extra): Does the explanation match the evidence? It checks claims against sources, a screening signal, not a truth verdict. [PyPI](https://pypi.org/project/faithcheck-ai/)
- **judgeaudit** (R sister): Can an LLM judge be trusted, and how far? It lives on CRAN, so pip cannot install it. Install it from CRAN in R. [CRAN](https://CRAN.R-project.org/package=judgeaudit)

## Screenshots

Python packages only. judgeaudit is documented on CRAN.

![evalcheckverse versions](https://raw.githubusercontent.com/pchi1606/evalcheckverse/main/docs/screenshots/evalcheckverse.png)
![benchtruthai output](https://raw.githubusercontent.com/pchi1606/evalcheckverse/main/docs/screenshots/benchtruthai.png)
![parseaudit output](https://raw.githubusercontent.com/pchi1606/evalcheckverse/main/docs/screenshots/parseaudit.png)
![detectaudit output](https://raw.githubusercontent.com/pchi1606/evalcheckverse/main/docs/screenshots/detectaudit.png)
![cueaudit output](https://raw.githubusercontent.com/pchi1606/evalcheckverse/main/docs/screenshots/cueaudit.png)
![faithcheck-ai output](https://raw.githubusercontent.com/pchi1606/evalcheckverse/main/docs/screenshots/faithcheck-ai.png)

## Use

```python
import evalcheckverse

print(evalcheckverse.versions())
print([member.name for member in evalcheckverse.members("released")])
print(evalcheckverse.cite("parseaudit"))
```

```bash
evalcheckverse
evalcheckverse --versions
evalcheckverse --cite parseaudit
```

Import each member by its own name, as before. One exception: the faithcheck-ai distribution imports as faithcheckai. This package does not copy member functions into one shared namespace.

## Citation

Cite the member package and the version you used. Never cite only the umbrella for work done by a member. Each member keeps its own citation, license, and release record. Versions below were current on December 29, 2026. Always cite the version you actually used.

### benchtruthai (core)

- Version: 0.1.6
- PyPI: https://pypi.org/project/benchtruthai/
- Repository: https://github.com/pchi1606/benchmark-ground-truth-audit
- License: composite. MIT for code and tooling, CC-BY-SA-4.0 for MAMO records, CC-BY-NC-4.0 for IndustryOR records. See its NOTICES file.
- DOI: none

```bibtex
@software{rangaraju_benchtruthai,
  author  = {Rangaraju, Prabhu},
  title   = {benchtruthai: Score optimization modeling predictions against solver audited ground truth},
  version = {0.1.6},
  year    = {2026},
  url     = {https://pypi.org/project/benchtruthai/}
}
```

### parseaudit (core)

- Version: 0.1.0
- PyPI: https://pypi.org/project/parseaudit/
- Repository: https://github.com/pchi1606/parseaudit
- License: MIT
- DOI: none

```bibtex
@software{rangaraju_parseaudit,
  author  = {Rangaraju, Prabhu},
  title   = {parseaudit: Rescore Saved Generations Under Stated Extraction Rules},
  version = {0.1.0},
  year    = {2026},
  url     = {https://pypi.org/project/parseaudit/}
}
```

### detectaudit (core)

- Version: 0.1.0
- PyPI: https://pypi.org/project/detectaudit/
- Repository: https://github.com/pchi1606/detectaudit
- License: MIT
- DOI: none

```bibtex
@software{rangaraju_detectaudit,
  author  = {Rangaraju, Prabhu},
  title   = {detectaudit: Paired Stability Audit of Detector and Judge Scores},
  version = {0.1.0},
  year    = {2026},
  url     = {https://pypi.org/project/detectaudit/}
}
```

### cueaudit (extra)

- Version: 0.1.4
- PyPI: https://pypi.org/project/cueaudit/
- Repository: https://github.com/pchi1606/cueaudit
- License: MIT
- DOI: none

```bibtex
@software{rangaraju_cueaudit,
  author  = {Rangaraju, Prabhu},
  title   = {cueaudit: a deterministic audit of multiple choice benchmark items for item writing flaws},
  version = {0.1.4},
  year    = {2026},
  url     = {https://pypi.org/project/cueaudit/}
}
```

### faithcheck-ai (extra)

- Version: 0.1.2
- PyPI: https://pypi.org/project/faithcheck-ai/
- Repository: https://github.com/pchi1606/faithcheck-ai
- License: MIT
- DOI: none

```bibtex
@software{rangaraju_faithcheck_ai,
  author  = {Rangaraju, Prabhu},
  title   = {faithcheck-ai},
  version = {0.1.2},
  year    = {2026},
  url     = {https://pypi.org/project/faithcheck-ai/}
}
```

### judgeaudit (R sister)

- Version: 0.1.0 on CRAN
- CRAN: https://CRAN.R-project.org/package=judgeaudit
- Repository: https://github.com/pchi1606/judgeaudit
- License: MIT
- DOI: 10.32614/CRAN.package.judgeaudit

```bibtex
@software{rangaraju_judgeaudit,
  author  = {Rangaraju, Prabhu},
  title   = {judgeaudit},
  version = {0.1.0},
  year    = {2026},
  doi     = {10.32614/CRAN.package.judgeaudit},
  url     = {https://CRAN.R-project.org/package=judgeaudit}
}
```

### evalcheckverse (umbrella)

Cite the umbrella only for the umbrella itself, for example its install or registry. For member work, cite the member above.

- Version: 0.1.4
- PyPI: https://pypi.org/project/evalcheckverse/
- Repository: https://github.com/pchi1606/evalcheckverse
- License: MIT
- DOI: none

```bibtex
@software{rangaraju_evalcheckverse,
  author  = {Rangaraju, Prabhu},
  title   = {evalcheckverse},
  version = {0.1.4},
  year    = {2026},
  url     = {https://pypi.org/project/evalcheckverse/}
}
```

## Why separate

Separate packages keep separate citations, users, issues, and release checks. One front door makes them easier to find and install together. Downloads, stars, and listing in this umbrella do not prove that anyone uses a member.

## License

MIT for this umbrella. Each member keeps its own license and release record. The plain install includes benchtruthai, whose bundled data records include CC-BY-SA-4.0 and CC-BY-NC-4.0 (not for commercial use) material; see benchtruthai's NOTICES before commercial use. The umbrella code itself is MIT.
