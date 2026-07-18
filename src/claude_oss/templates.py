"""Common prompt templates for OSS engineering workflows."""
TEMPLATES = {
    "code_review": "Review this pull request for bugs, security issues, and maintainability:\n\n{diff}",
    "readme": "Write a clear README for the following project description:\n\n{desc}",
    "tests": "Propose unit tests for this function:\n\n{code}",
}

def render(name: str, **kwargs) -> str:
    if name not in TEMPLATES:
        raise KeyError(f"unknown template: {name}")
    return TEMPLATES[name].format(**kwargs)
