import pytest

from app.utils.file_handler import delete_file, save_file_bytes
from app.utils.validators import detect_content_type, validate_file_size, validate_file_type


@pytest.mark.parametrize(
    ("mime", "expected"),
    [
        ("image/jpeg", True),
        ("image/png", True),
        ("image/webp", True),
        ("video/mp4", True),
        ("video/quicktime", True),
        ("image/gif", False),
        ("image/svg+xml", False),
        ("video/x-matroska", False),
        ("application/pdf", False),
        ("", False),
    ],
)
def test_validate_file_type(mime, expected):
    assert validate_file_type(mime) is expected


def test_validate_file_size_boundaries():
    assert validate_file_size(10, max_size=10)
    assert not validate_file_size(11, max_size=10)


def test_detect_content_type_returns_none_for_unknown_or_short_input():
    assert detect_content_type(b"") is None
    assert detect_content_type(b"\xff\xd8") is None
    assert detect_content_type(b"RIFF\x00\x00\x00\x00WAVE") is None


def test_save_and_delete_file(tmp_path):
    path = save_file_bytes(b"datos", "image/png", str(tmp_path))
    assert path.endswith(".png")
    assert delete_file(path, str(tmp_path)) is True
    assert delete_file(path, str(tmp_path)) is False  # ya no existe


@pytest.mark.parametrize("path", [None, "", "/etc/hosts"])
def test_delete_file_ignores_empty_or_outside_paths(tmp_path, path):
    assert delete_file(path, str(tmp_path)) is False
