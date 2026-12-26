# evalcheckverse

One install brings in separate packages that audit AI evaluation.
Each package answers one question. Each package keeps its own code,
version, release record, and citation. This umbrella merges nothing.

## Install

```bash
pip install evalcheckverse
pip install "evalcheckverse[all]"
pip install "evalcheckverse[cue]"
pip install "evalcheckverse[faith]"
```

The plain install brings in benchtruthai, parseaudit, and
detectaudit. The all option also brings in cueaudit and
faithcheck-ai. You can still install any one member on its own.

judgeaudit is the R sister package. It lives on CRAN, so pip cannot
install it. Install it from CRAN in R.

## Members

| Package | Question it answers | Install |
|---|---|---|
| [benchtruthai](https://pypi.org/project/benchtruthai/) | Do benchmark ground truth labels hold up when solved again? | core |
| [parseaudit](https://pypi.org/project/parseaudit/) | Does parsed AI output keep meaning, sign, unit, and row? | core |
| [detectaudit](https://pypi.org/project/detectaudit/) | Does a detector verdict hold on held out data? | core |
| [cueaudit](https://pypi.org/project/cueaudit/) | Do evaluation cues leak the answer? | extra |
| [faithcheck-ai](https://pypi.org/project/faithcheck-ai/) | Does the explanation match the evidence? | extra |
| [judgeaudit](https://CRAN.R-project.org/package=judgeaudit) | Can an LLM judge be trusted, and how far? | R sister |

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

Import each member by its own name, as before. This package does
not copy member functions into one shared name space.

## Citation

Cite the member package and the version you used. Never cite only
the umbrella for work done by a member. judgeaudit has CRAN DOI
10.32614/CRAN.package.judgeaudit.

## Why separate

Separate packages keep separate citations, users, issues, and
release checks. One front door makes them easier to find and
install together. Downloads, stars, and listing in this umbrella
do not prove that anyone uses a member.

## License

MIT. Each member keeps its own license and release record.
