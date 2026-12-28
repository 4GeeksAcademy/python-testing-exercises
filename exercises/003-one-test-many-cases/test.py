"""This file checks YOUR tests. It runs them with the correct app.py, and then with broken versions."""
import ast
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

HERE = Path(__file__).parent
SUITE = HERE / "test_tickets.py"
MUTANTS = runpy.run_path(str(HERE / "mutants.hide.py"))["MUTANTS"]


def run_suite(code):
    """Run the student's tests against one version of app.py."""
    with tempfile.TemporaryDirectory() as folder:
        shutil.copy(SUITE, folder)
        Path(folder, "app.py").write_text(code, encoding="utf-8")
        command = [sys.executable, "-m", "pytest", "-q", "--tb=short", "-p", "no:cacheprovider", SUITE.name]
        return subprocess.run(command, cwd=folder, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=40)


def reason(result):
    lines = [line[1:].strip() for line in result.stdout.splitlines() if line.startswith("E ")]
    return " | ".join(lines[:3]) or result.stdout.strip()[-300:]


def correct_code():
    return (HERE / "app.py").read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def result():
    """The result of the student's tests with the correct app.py."""
    return run_suite(correct_code())


def passed(result):
    found = re.search(r"(\d+) passed", result.stdout)
    return int(found.group(1)) if found else 0


@pytest.mark.it("test_tickets.py should have tests that pass with the correct app.py")
def test_suite_passes(result):
    assert result.returncode != 5, "There are no tests yet. The name of each one must start with test_"
    assert result.returncode == 0, f"app.py is correct, but your tests don't pass: {reason(result)}"


@pytest.mark.it("You should use parametrize with at least 6 cases")
def test_parametrize(result):
    attributes = [node.attr for node in ast.walk(ast.parse(SUITE.read_text(encoding="utf-8"))) if isinstance(node, ast.Attribute)]
    assert "parametrize" in attributes, "Use @pytest.mark.parametrize to run the same test with many cases"
    assert passed(result) >= 6, f"Only {passed(result)} cases passed. Write at least 6"


@pytest.mark.it("Your tests should fail when somebody breaks app.py")
def test_catch_bugs(result):
    if result.returncode != 0:
        pytest.fail("First, your tests must pass with the correct app.py")
    with ThreadPoolExecutor(4) as pool:
        codes = list(pool.map(lambda mutant: run_suite(mutant[1]).returncode, MUTANTS))
    missed = [hint for (hint, _), code in zip(MUTANTS, codes) if code != 1]
    assert not missed, f"{len(missed)} of {len(MUTANTS)} bugs not caught. Look at: {'; '.join(missed)}"
