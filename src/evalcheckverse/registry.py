"""Registry of member packages.

Each member stays separate and citable. The umbrella never merges
code, versions, releases, or citations.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Member:
    """One member package and its release status."""

    name: str
    question: str
    status: str
    cite: str
    install: str
    kind: str = "listed"
    distribution: str = ""


MEMBERS = (
    Member("benchtruthai", "Do benchmark labels hold up when checked again?", "released", "Cite benchtruthai itself, version used", "https://pypi.org/project/benchtruthai/", kind="core", distribution="benchtruthai"),
    Member("parseaudit", "Does parsed AI output keep meaning, sign, unit, and row?", "released", "Cite parseaudit itself, version used", "https://pypi.org/project/parseaudit/", kind="core", distribution="parseaudit"),
    Member("detectaudit", "Does a detector verdict hold on data it has not seen?", "released", "Cite detectaudit itself, version used", "https://pypi.org/project/detectaudit/", kind="core", distribution="detectaudit"),
    Member("cueaudit", "Do evaluation cues leak the answer?", "released", "Cite cueaudit itself, version used", "https://pypi.org/project/cueaudit/", kind="extra", distribution="cueaudit"),
    Member("faithcheck-ai", "Does the explanation match the evidence?", "released", "Cite faithcheck-ai itself, version used", "https://pypi.org/project/faithcheck-ai/", kind="extra", distribution="faithcheck-ai"),
    Member("judgeaudit", "Can an LLM judge be trusted, and how far?", "released", "Cite judgeaudit itself; CRAN DOI 10.32614/CRAN.package.judgeaudit", "https://CRAN.R-project.org/package=judgeaudit", kind="sister", distribution=""),
)

STATUSES = {"released"}


def install_link_ok(member):
    """Released members carry a public link; others must not."""
    if member.status == "released":
        return (member.install.startswith("https://")
                and len(member.install) > len("https://"))
    return "://" not in member.install


def members(status=None):
    """Return members, optionally filtered by one known status."""
    if status is not None and (not isinstance(status, str)
                               or status not in STATUSES):
        raise ValueError(status)
    return [member for member in MEMBERS if status is None or member.status == status]


def get(name):
    """Return the member with this exact name, or raise KeyError."""
    for member in MEMBERS:
        if member.name == name:
            return member
    raise KeyError(name)


def versions():
    """Return installed versions for Python members, or None when absent."""
    from importlib.metadata import PackageNotFoundError, version

    found = {}
    for member in MEMBERS:
        if not member.distribution:
            continue
        try:
            found[member.name] = version(member.distribution)
        except PackageNotFoundError:
            found[member.name] = None
    return found


def cite(name=None):
    """Return citation guidance for one member or for every member."""
    if name is not None:
        member = get(name)
        return member.cite + "."
    lines = ["Cite each member package you used, with its version."]
    lines.extend(f"{member.name}: {member.cite}." for member in MEMBERS)
    return "\n".join(lines)
