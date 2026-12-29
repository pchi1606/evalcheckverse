"""Tests for the member registry and its release honesty rules."""

from evalcheckverse import MEMBERS, get, members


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
    """No non released member carries a public release link."""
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
