"""Detect damaged/restored artifacts before attributing failures to credentials."""

from pathlib import Path
from zipfile import ZipFile

import pytest

from scripts.package_release import build, verify, INTEGRITY, PREFIX

ROOT = Path(__file__).resolve().parents[1]


def test_release_build_is_reproducible_and_pinned(tmp_path):
    first = build(ROOT, tmp_path / "first.zip")
    second = build(ROOT, tmp_path / "second.zip")
    assert first == second
    assert first["client"] == "pybirdbuddy-plus==0.4.0"
    assert verify(tmp_path / "first.zip") == first


@pytest.mark.parametrize("mode", ["empty", "missing", "unsafe"])
def test_damaged_release_is_not_an_authentication_problem(tmp_path, mode):
    path = tmp_path / "package.zip"
    build(ROOT, path)
    with ZipFile(path) as archive:
        files = {name: archive.read(name) for name in archive.namelist()}
    if mode == "empty":
        files[PREFIX + "coordinator.py"] = b""
    elif mode == "missing":
        files.pop(PREFIX + "coordinator.py")
    else:
        files["../outside.py"] = b"pass"
    with ZipFile(path, "w") as archive:
        for name, value in files.items():
            archive.writestr(name, value)
    with pytest.raises(ValueError, match="checksum|unsafe"):
        verify(path)


def test_empty_file_rejected_even_if_checksum_is_recomputed(tmp_path):
    import json
    from hashlib import sha256

    path = tmp_path / "package.zip"
    build(ROOT, path)
    with ZipFile(path) as archive:
        files = {name: archive.read(name) for name in archive.namelist()}
    files[PREFIX + "coordinator.py"] = b""
    data = json.loads(files[INTEGRITY])
    data["files"][PREFIX + "coordinator.py"] = sha256(b"").hexdigest()
    files[INTEGRITY] = json.dumps(data).encode()
    with ZipFile(path, "w") as archive:
        for name, value in files.items():
            archive.writestr(name, value)
    with pytest.raises(ValueError, match="Empty integration file"):
        verify(path)


@pytest.mark.parametrize(
    "pin",
    [
        "pybirdbuddy-plus>=0.4.0",
        "pybirdbuddy==0.4.0",
        "pybirdbuddy-plus@git+https://example.invalid/fork@main",
        "pybirdbuddy-plus==0.4.0.dev1",
    ],
)
def test_release_rejects_non_pypi_or_unstable_client(tmp_path, pin):
    import json
    from scripts.package_release import _validate_files

    path = tmp_path / "release.zip"
    build(ROOT, path)
    with ZipFile(path) as archive:
        files = {name: archive.read(name) for name in archive.namelist()}
    manifest = json.loads(files[PREFIX + "manifest.json"])
    manifest["requirements"][-1] = pin
    files[PREFIX + "manifest.json"] = json.dumps(manifest).encode()
    with pytest.raises(ValueError, match="PyPI"):
        _validate_files(files)


def test_all_brand_variants_ship_as_transparent_png(tmp_path):
    from io import BytesIO
    from PIL import Image

    path = tmp_path / "release.zip"
    build(ROOT, path)
    with ZipFile(path) as archive:
        for base, dimensions in (
            ("icon", (256, 256)),
            ("logo", (512, 128)),
            ("dark_logo", (512, 128)),
        ):
            for suffix, scale in (("", 1), ("@2x", 2)):
                with Image.open(
                    BytesIO(archive.read(f"{PREFIX}brand/{base}{suffix}.png"))
                ) as picture:
                    assert picture.format == "PNG"
                    assert picture.size == tuple(n * scale for n in dimensions)
                    assert picture.mode == "RGBA"
                    assert picture.getextrema()[-1] == (0, 255)
