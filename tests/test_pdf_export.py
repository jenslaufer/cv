import pytest

from gen import exporters


def test_pdf_export_fails_when_chromium_writes_nothing(tmp_path, monkeypatch):
    """A stale PDF must not pass as fresh output.

    Snap Chromium cannot read /tmp or hidden dirs and then writes nothing;
    the old PDF stayed and passed the size check (2026-12-06, PR #23).
    """
    html = tmp_path / "index.html"
    html.write_text("<html></html>")
    pdf = tmp_path / "cv.pdf"
    pdf.write_bytes(b"%PDF stale" * 500)
    monkeypatch.setattr(exporters, "_chromium", lambda: "true")

    with pytest.raises(RuntimeError, match="no usable file"):
        exporters.to_pdf(html, pdf)
    assert not pdf.exists()
