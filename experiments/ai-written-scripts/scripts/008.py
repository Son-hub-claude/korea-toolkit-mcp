# packages: pytest
# task: write tests with fixtures and parametrize and run them
import sys
from pathlib import Path

import pytest

TEST_CODE = '''
import pytest

def slugify(text):
    return "-".join(text.lower().split())

@pytest.fixture
def words():
    return ["Hello World", "Py Test"]

@pytest.mark.parametrize("raw,expected", [("A B", "a-b"), ("  x  ", "x")])
def test_slugify(raw, expected):
    assert slugify(raw) == expected

def test_words(words):
    assert [slugify(w) for w in words] == ["hello-world", "py-test"]

def test_tmp(tmp_path):
    f = tmp_path / "a.txt"
    f.write_text("hi")
    assert f.read_text() == "hi"

def test_raises():
    with pytest.raises(ZeroDivisionError):
        1 / 0

def test_env(monkeypatch):
    import os
    monkeypatch.setenv("MODE", "test")
    assert os.environ["MODE"] == "test"
'''

Path("test_sample_slug.py").write_text(TEST_CODE)
code = pytest.main(["-v", "test_sample_slug.py"])
print("exit code:", int(code))
sys.exit(code)
