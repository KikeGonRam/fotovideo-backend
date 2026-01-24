import pytest
from pathlib import Path


def test_media_dirs_exist():
    p = Path(__file__).resolve().parents[2] / "media"
    assert p.exists()
    assert (p / "images").exists()
    assert (p / "videos").exists()
