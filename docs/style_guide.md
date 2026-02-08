# Style Guide: Google-Style Docstrings

This repository uses **Google-style docstrings** to keep code self-explanatory and
team-friendly. The goal is clarity, consistency, and maintainability.

> Rule of thumb: **Type hints declare types. Docstrings explain behavior.**

---

## 1) When docstrings are required

Docstrings are **required** for:
- Public modules (recommended for principle modules)
- Public classes
- Public functions/methods
- Any function that raises non-obvious exceptions or has tricky behavior
- Anything that will be imported/used outside its own module (public API surface)

Docstrings are **optional** for:
- Private helpers prefixed with `_` (unless complex or reused)
- Short test helpers where intent is obvious

---

## 2) What docstrings should contain

Docstrings should answer:
- **What** it does (1-line summary)
- **Why** it exists (only when the design choice isn't obvious)
- **Constraints** and **invariants**
- **Side effects** (I/O, mutation, network, file writes, logging, etc.)
- **Raises** for non-obvious or important exceptions

Docstrings should **not**:
- Duplicate type hints (avoid repeating types in Args/Returns)
- Describe implementation details line-by-line
- Drift from the code (update docstrings when behavior changes)

---

## 3) Docstring format (Google style)

### Template for functions

```python
def example(arg1: str, arg2: int) -> bool:
    """One-line summary in present tense.

    Optional longer explanation if needed. Keep it practical and specific.

    Args:
        arg1: Description of arg1.
        arg2: Description of arg2.

    Returns:
        Description of the return value.

    Raises:
        ValueError: When inputs are invalid.
        RuntimeError: When an external dependency fails.
    """
    ...
