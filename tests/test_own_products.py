"""The CV shows own products with paying customers, in both languages.

Why (2026-12-21): Five Glaciers turned Jens down and picked applicants with "an AI product of
their own in production, used by paying customers". The CV named live payments but no customer,
and left out Bieterpost, the own product that runs on Claude.
"""
import pytest

from gen import parse

PAYING = {"de": "über 40 zahlende", "en": "over 40 paying"}
CUSTOMER_WORDS = {"de": "zahlende", "en": "paying"}


def _project(lang, needle):
    hits = [p for p in parse.parse(lang=lang)["projects"] if needle in p["title"]]
    assert len(hits) == 1, f"{needle}: {len(hits)} projects"
    return hits[0]


@pytest.mark.parametrize("lang", ["de", "en"])
def test_extensions_name_their_paying_customers(lang):
    assert PAYING[lang] in _project(lang, "FinGrab")["desc"]


@pytest.mark.parametrize("lang", ["de", "en"])
def test_a_highlight_names_products_with_paying_customers(lang):
    assert any(PAYING[lang] in h and "Bieterpost" in h for h in parse.parse(lang=lang)["highlights"])


@pytest.mark.parametrize("lang", ["de", "en"])
def test_bieterpost_is_listed_as_an_ai_product(lang):
    p = _project(lang, "Bieterpost")
    assert "Claude" in p["desc"] and "bieterpost.de" in p["desc"]
    assert "Claude / Anthropic API" in p["tech"]


@pytest.mark.parametrize("lang", ["de", "en"])
def test_bieterpost_claims_no_customers(lang):
    """It has none (2026-12-22). Drop this test with the first real sale."""
    assert CUSTOMER_WORDS[lang] not in _project(lang, "Bieterpost")["desc"].lower()
