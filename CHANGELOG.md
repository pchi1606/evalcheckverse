# Changelog

## 0.1.4 (2026-12-29)

- Citation section lists each individual package with version,
  repository, PyPI or CRAN link, license, DOI where one exists,
  and a BibTeX entry per package.
- Docs only. No code behavior or member list change.

## 0.1.3 (2026-12-29)

- Clearer description: three core packages, two extras, simple
  one line detail for every member, judgeaudit as R sister.
- Screenshots for the Python packages in the README.
- Docs only. No code behavior or member list change.

## 0.1.2 (2026-12-29)

- cue extra carries a Python 3.11 to 3.12 marker, so installs on
  other versions skip cueaudit instead of failing.
- Publish workflow checks the version in pyproject,
  __init__ and CITATION.cff, and smoke tests the built wheel.
- CITATION.cff gains type and date-released.
- CLI help text for --status and --cite.
- Registry link rule is tested on a constructed local member.
- Publish workflow also installs the wheel with all extras in a
  clean environment and checks the result.

## 0.1.1

- Umbrella over benchtruthai, parseaudit and detectaudit, with
  cueaudit and faithcheck-ai as extras. Members stay separate
  and citable.
