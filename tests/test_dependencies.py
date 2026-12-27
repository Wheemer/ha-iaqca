"""Verify the complete development stack uses the intended test environment."""

from importlib.metadata import requires, version
from importlib.util import find_spec
from pathlib import Path

from packaging.requirements import Requirement

ROOT = Path(__file__).resolve().parents[1]


def requirement(path: str, name: str) -> Requirement:
    """Read one direct requirement without following included files."""
    for line in (ROOT / path).read_text().splitlines():
        if line.strip() and not line.startswith(("#", "-")):
            item = Requirement(line)
            if item.name.lower() == name.lower():
                return item
    raise AssertionError(f"Missing {name} in {path}")


def test_core_matches_maintained_fixtures():
    """Dependency resolution must not silently downgrade the intended fixtures."""
    fixture = requirement("requirements-test.txt", "pytest-homeassistant")
    assert version(fixture.name) in fixture.specifier
    core = next(
        item
        for line in requires(fixture.name) or []
        if (item := Requirement(line)).name == "homeassistant"
    )
    assert version(core.name) in core.specifier


def test_bluetooth_bound_matches_fixture_api():
    """Keep API-breaking Bluetooth releases out until fixtures support them."""
    plugin = find_spec("pytest_homeassistant.plugins")
    assert plugin is not None
    assert plugin.origin is not None
    if "habluetooth.util.recover_adapter" in Path(plugin.origin).read_text():
        bluetooth = requirement("requirements-test.txt", "habluetooth")
        assert "10.0.0" not in bluetooth.specifier


def test_release_tooling_is_installed_with_the_tests():
    """Development-only dependency PRs must be exercised by the test environment."""
    github = requirement("requirements-dev.txt", "PyGithub")
    assert version(github.name) in github.specifier


def test_unused_httpx_plugin_does_not_preload_legacy_httpx(pytestconfig):
    """Let Core install its httpx2 alias before anything imports legacy httpx."""
    assert not pytestconfig.pluginmanager.hasplugin("respx")
