# AGENTS.md

`ovos-yes-no-plugin` is an OpenVoiceOS `opm.agents.yesno` plugin. It reads a reply to a yes/no question with word lists for each language.

## Map

| Path | Content |
|---|---|
| `ovos_yes_no/__init__.py` | `HeuristicYesNoEngine`: list loading, normalization, language match, decision |
| `ovos_yes_no/locale/<tag>/yesno.json` | Word lists: `yes`, `no`, `neutral_yes`, `neutral_no` |
| `ovos_yes_no/version.py` | Version. The release workflows write it; do not edit it |
| `tests/test_sentences_<code>.json` | Test replies under `yes`, `no` and `null` |
| `tests/sentence_rows.py` | Row loader for tests with expected failures |
| `docs/` | User documentation and `check_examples.py` |
| `pyproject.toml` | Metadata, dependencies, entry point, locale package data |

## Setup and checks

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
uv pip install --python .venv/bin/python ruff
.venv/bin/python -m pytest tests          # .github/workflows/build-tests.yml
.venv/bin/ruff check .                    # .github/workflows/lint.yml
python3 docs/check_examples.py            # README and docs against the sources
```

CI also runs these files of `.github/workflows/`. Each one calls a reusable workflow of `OpenVoiceOS/gh-automations`:

- `coverage.yml`: at least 80 percent coverage of `ovos_yes_no`.
- `opm-check.yml`: the plugin manager finds and loads `ovos-yes-no-plugin`.
- `license_check.yml`, `pip_audit.yml`, `repo-health.yml`, `release-preview.yml`.

## Rules that tests enforce

- Loaded word lists are lower case (`tests/test_yn_case.py`).
- No locale entry starts with a `<key>[<n>]:` prefix (`tests/test_yn_kab.py`).
- The `kab-DZ` file has exactly four lists and 39 entries, and each entry gives the answer of its list (`tests/test_yn_kab.py`). Change the test when you change the file.
- `KNOWN_WRONG` rows are strict expected failures. When a change makes a row pass, remove the row.
- A `yes` entry inside a `no` entry is not a yes, in any list order (`tests/test_yn_longest.py`).

## Change rules

- A word list entry is a regular expression between word boundaries. See `docs/languages.md`.
- `ovos-workshop` calls `yes_or_no(question, response, lang)`. Keep that signature.
- When you change a word list, a test sentence or an expected failure, run `docs/check_examples.py`.
