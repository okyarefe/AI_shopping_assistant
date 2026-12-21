---
name: commit
description: Use when writing a git commit message or making a commit in this repository.
---

# Commit messages

Follow Conventional Commits 1.0.0: https://www.conventionalcommits.org/en/v1.0.0/

## Format

```
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

## Types

- `feat`: a new feature
- `fix`: a bug fix
- `docs`: documentation only
- `refactor`: code change that neither fixes a bug nor adds a feature
- `test`: adding or changing tests
- `perf`: performance improvement
- `build`: dependencies or build setup
- `ci`: CI/CD configuration
- `style`: formatting only, no logic change
- `chore`: other maintenance
- `revert`: reverts earlier commits; add a `Refs:` footer with their hashes

## Scopes

`backend`, `search`, `agent`, `widget`, `admin`, `evals`, `infra`, `docs`

## Rules

- Description: imperative mood, lowercase, no trailing period, under 72 characters.
- Add a body, one blank line after the description, when the reason for the change is not obvious.
- Footers go one blank line after the body, as `Token: value`; tokens use `-` instead of spaces (e.g. `Refs: #12`).
- Breaking change: add `!` before the colon (`feat(search)!: ...`), or a footer `BREAKING CHANGE: <what changed>` in uppercase.
- One logical change per commit. If a change fits more than one type, split it into several commits.
- Keep the type lowercase.

## Examples

```
feat(search): add hybrid search with price filter
fix(agent): stop loop after max tool calls
docs(readme): add architecture diagram
test(search): cover out-of-stock filtering
build(backend): add pgvector dependency
```

```
fix(agent): prevent duplicate product recommendations

The agent searched the same category twice when the user repeated
a need. Deduplicate product IDs before building the answer.

Refs: #14
```
