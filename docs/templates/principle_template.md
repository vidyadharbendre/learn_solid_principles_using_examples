# {Principle Name}

## Definition
## Problem
## Refactor Steps
## Code
## Tests
## Notes

---

### `docs/templates/principle_template.md`

```markdown
# <PRINCIPLE> — <Full Name>

## Intent
Explain what the principle protects you from and why it matters in team-scale systems.

## Anti-pattern
Describe the common failure mode that violates this principle.

## Phased Learning Format

### Phase 1 — Problem (Violation)
- What is the naive implementation?
- Why does it break in real teams?
- What changes become fragile?

**Files**
- `src/<principle>/phase1_problem.py`
- `tests/test_<principle>.py`

### Phase 2 — Refactor (Better Structure)
- Introduce the core refactor that aligns with the principle.
- Explain what changed conceptually.

**Files**
- `src/<principle>/phase2_refactor.py`
- `tests/test_<principle>.py` (extended)

### Phase 3 — Scalable Pattern (Team-Ready)
- Introduce a pattern that scales (factory, strategy, adapter, etc.)
- Explain how this keeps future changes isolated.

**Files**
- `src/<principle>/phase3_pattern.py`
- `tests/test_<principle>.py` (final)

---

## Testing Guidance
- Write tests for each phase.
- Tests should prove both:
  - correct behavior
  - correct *boundaries* (invalid inputs, unsupported operations)

---

## Review Checklist
- [ ] Code follows Google-style docstrings
- [ ] Phase 1 clearly violates the principle
- [ ] Phase 2 improves structure without overengineering
- [ ] Phase 3 supports extension without modifying core logic
- [ ] Tests cover happy path + failure cases
- [ ] Docs explain the “why”, not just the “what”
