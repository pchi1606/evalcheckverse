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
detectaudit. This package needs Python 3.10 or later. The cue
and all options also bring in cueaudit on Python 3.11 and 3.12,
which are the versions cueaudit supports; on other versions pip
skips cueaudit instead of failing the install. The faith option
brings in faithcheck-ai. You can still install any one
member on its own.

judgeaudit is the R sister package. It lives on CRAN, so pip cannot
install it. Install it from CRAN in R.

## Members

| Package | Question it answers | Install |
|---|---|---|
| [benchtruthai](https://pypi.org/project/benchtruthai/) | Do benchmark labels hold up when checked again? | core |
| [parseaudit](https://pypi.org/project/parseaudit/) | Does parsed AI output keep meaning, sign, unit, and row? | core |
| [detectaudit](https://pypi.org/project/detectaudit/) | Does a detector verdict hold on data it has not seen? | core |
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

Import each member by its own name, as before. One exception:
the faithcheck-ai distribution imports as faithcheckai. This
package does not copy member functions into one shared namespace.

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

MIT for this umbrella. Each member keeps its own license and release
record. The plain install includes benchtruthai, whose bundled data
records include CC-BY-SA-4.0 and CC-BY-NC-4.0 (not for commercial use)
material; see benchtruthai's NOTICES before commercial use. The
umbrella code itself is MIT.
