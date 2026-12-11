from src.graph.cycle_detection import CycleDetector
from src.resolver.conflict_detector import find_conflicts

PACKAGES = {
    1: {"name": "Flask", "version": "3.0.0"},
    2: {"name": "Werkzeug", "version": "1.0.0"},
    3: {"name": "Jinja2", "version": "3.1.0"},
}


def test_find_cycle_returns_full_path():
    graph = {"A": ["B"], "B": ["C"], "C": ["A"]}
    assert CycleDetector(graph).find_cycle() == ["A", "B", "C", "A"]


def test_find_cycle_none_for_dag():
    graph = {"Flask": ["Werkzeug", "Jinja2"], "Jinja2": [], "Werkzeug": []}
    assert CycleDetector(graph).find_cycle() is None


def test_find_cycle_start_ignores_unreachable_cycle():
    graph = {"Flask": ["Jinja2"], "Jinja2": [], "X": ["Y"], "Y": ["X"]}
    assert CycleDetector(graph).find_cycle(start="Flask") is None
    assert CycleDetector(graph).find_cycle(start="X") == ["X", "Y", "X"]


def test_find_cycle_start_unknown_package():
    assert CycleDetector({"A": []}).find_cycle(start="nope") is None


def test_version_conflict_on_installed_packages():
    deps = [(1, 2, ">=2.0")]
    result = find_conflicts(PACKAGES, deps, {1, 2})
    assert result == [{
        "type": "version", "package": "Flask", "dependency": "Werkzeug",
        "required": ">=2.0", "installed": "1.0.0",
    }]


def test_missing_dependency_when_not_installed():
    deps = [(1, 3, ">=3.0")]
    result = find_conflicts(PACKAGES, deps, {1})
    assert [c["type"] for c in result] == ["missing"]


def test_uninstalled_parent_is_ignored():
    deps = [(1, 2, ">=2.0")]
    assert find_conflicts(PACKAGES, deps, {2}) == []


def test_no_conflict_when_compatible():
    deps = [(1, 3, ">=3.0")]
    assert find_conflicts(PACKAGES, deps, {1, 3}) == []
