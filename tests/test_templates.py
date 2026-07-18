from claude_oss.templates import render

def test_code_review_template():
    out = render("code_review", diff="def add(a,b): return a+b")
    assert "pull request" in out.lower()
    assert "def add" in out
