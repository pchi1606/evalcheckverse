"""Tests for the member registry and its release honesty rules."""

from evalcheckverse import MEMBERS, get, members
from evalcheckverse.registry import Member, install_link_ok


def test_unique_names():
    """Member names are unique."""
    assert len({member.name for member in MEMBERS}) == len(MEMBERS)


def test_separate_citation():
    """Every member is cited itself, never only through the umbrella."""
    assert all("itself" in member.cite for member in MEMBERS)


def test_status_filter():
    """Status filtering returns only members with that status."""
    assert all(member.status == "released" for member in members("released"))


def test_get():
    """Exact name lookup returns the named member."""
    assert get("judgeaudit").status == "released"


def test_no_member_merged():
    """The registry holds six members."""
    assert len(MEMBERS) == 6


def test_released_count():
    """Six members are released, including parseaudit and detectaudit."""
    assert len(members("released")) == 6
    assert get("parseaudit").status == "released"
    assert get("detectaudit").status == "released"


def test_bad_status():
    """An unknown status is refused."""
    try:
        members("bogus")
        assert False
    except ValueError:
        pass


def test_released_links():
    """Released members carry a public release link."""
    assert all(member.install.startswith("https://") for member in members("released"))


def test_local_no_link():
    """A constructed local member carries no public release link."""
    local = Member("example", "q?", "local", "Cite example itself",
                   "local", kind="listed")
    assert install_link_ok(local)
    bad = Member("example", "q?", "local", "Cite example itself",
                 "https://example.invalid/", kind="listed")
    assert not install_link_ok(bad)
    http = Member("example", "q?", "local", "Cite example itself",
                  "http://example.invalid/", kind="listed")
    assert not install_link_ok(http)
    bare = Member("example", "q?", "released", "Cite example itself",
                  "https://", kind="listed")
    assert not install_link_ok(bare)
    assert all(install_link_ok(member) for member in MEMBERS)
    assert all(
        not member.install.startswith("https://")
        for member in MEMBERS
        if member.status != "released"
    )


def test_core_and_extra_kinds():
    """Core and extra membership matches the install design."""
    from evalcheckverse import MEMBERS

    assert {m.name for m in MEMBERS if m.kind == "core"} == {
        "benchtruthai",
        "parseaudit",
        "detectaudit",
    }
    assert {m.name for m in MEMBERS if m.kind == "extra"} == {
        "cueaudit",
        "faithcheck-ai",
    }
    assert get("judgeaudit").kind == "sister"
    assert get("judgeaudit").distribution == ""


def test_versions_and_cite():
    """Version lookup and citation guidance cover Python members."""
    from evalcheckverse import cite, versions

    found = versions()
    assert set(found) == {
        "benchtruthai",
        "cueaudit",
        "faithcheck-ai",
        "parseaudit",
        "detectaudit",
    }
    assert "parseaudit itself" in cite("parseaudit")
    assert "judgeaudit" in cite()


def test_cli_versions_and_cite(capsys):
    """The command line prints versions and citation guidance."""
    from evalcheckverse.cli import main

    assert main(["--versions"]) == 0
    assert "benchtruthai" in capsys.readouterr().out
    assert main(["--cite", "detectaudit"]) == 0
    assert "detectaudit itself" in capsys.readouterr().out


def test_members_unhashable_status():
    """An unhashable status raises ValueError, not TypeError."""
    import pytest
    with pytest.raises(ValueError):
        members(["released"])


def test_cli_bad_cite_is_clean_error(capsys):
    """A typo in --cite exits via argparse, not a traceback."""
    import pytest
    from evalcheckverse.cli import main
    with pytest.raises(SystemExit) as exc:
        main(["--cite", "parseadit"])
    assert exc.value.code == 2


def test_cli_help_and_listing(capsys):
    """Help and the plain listing name every member."""
    import pytest
    from evalcheckverse.cli import main
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "--versions" in out and "--cite" in out
    assert main([]) == 0
    out = capsys.readouterr().out
    assert all(member.name in out for member in MEMBERS)


def test_get_unknown_and_cite_unknown():
    """Unknown names raise KeyError, never a silent default."""
    import pytest
    from evalcheckverse import cite
    with pytest.raises(KeyError):
        get("nope")
    with pytest.raises(KeyError):
        cite("nope")


def test_version_is_current():
    """The package version is 0.1.3 in this tree."""
    import evalcheckverse
    assert evalcheckverse.__version__ == "0.1.3"
