def clean_text(text: str) -> str:
    """
    Basic text cleanup utility.
    Removes whitespace and normalizes spacing.
    """
    return " ".join(text.strip().split())


def format_section(title: str, content: str) -> str:
    """
    Formats a section header and its content
    for consistent agent outputs.
    """
    return f"## {title}\n{content}\n"


def safe_get(d: dict, key: str, default=""):
    """
    Safely get a value from dictionary.
    """
    return d.get(key, default)
