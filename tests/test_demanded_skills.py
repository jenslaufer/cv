"""The skills section names what remote listings ask for, if a project proves it.

Measured 2027-01-02 on 660 remote contracting listings: 30 % name CI/CD, 9 % FastAPI.
Both stood in the project texts only, so a recruiter scanning the skills missed them.
"""
import pytest

from gen import parse


@pytest.mark.parametrize("lang", ["de", "en"])
@pytest.mark.parametrize("skill,tech", [("FastAPI", "FastAPI"), ("CI/CD (GitHub Actions)", "GitHub Actions")])
def test_demanded_skill_is_listed_and_backed_by_a_project(lang, skill, tech):
    d = parse.parse(lang=lang)
    assert skill in [s for group in d["skills"] for s in group["tags"]]
    assert any(tech in p["tech"] for p in d["projects"])
