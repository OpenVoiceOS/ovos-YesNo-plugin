# Languages

<!-- agent-hint
covers: the word list for each language tag, how a tag selects a list, how to edit a list
source: ovos_yes_no/locale/, ovos_yes_no/__init__.py, tests/
generated: no
verify: python3 docs/check_examples.py
see: docs/matching.md
-->

This page shows which word list reads each language tag, and how to add or correct a list.

## Support

Every list has `yes` and `no` entries. The last three columns say which other data the list has. "none" means that the plugin has no list for the language.

<!-- table: languages -->
| Tag | Word list | `neutral_yes` | `neutral_no` | Test sentences |
|---|---|---|---|---|
| `pt-PT` | `pt-BR` | yes | yes | yes |
| `pt-BR` | `pt-BR` | yes | yes | yes |
| `es-CO` | `es-ES` | yes | no | no |
| `fr-FR` | `fr-FR` | yes | yes | yes |
| `it-IT` | `it-IT` | yes | yes | yes |
| `de-DE` | `de-DE` | yes | yes | yes |
| `nl-NL` | `nl-NL` | yes | yes | yes |
| `da-DK` | `da-DK` | yes | yes | no |
| `kab` | `kab-DZ` | yes | yes | yes |
| `hi-IN` | none | no | no | no |
| `bn-IN` | none | no | no | no |
| `mwr` | none | no | no | no |
| `an` | `an` | yes | yes | no |
| `az` | `az` | no | no | no |
| `ca-ES` | `ca-ES` | yes | yes | yes |
| `cs-CZ` | `cs-CZ` | no | no | no |
| `en-US` | `en-US` | yes | yes | yes |
| `es-ES` | `es-ES` | yes | no | no |
| `eu-ES` | `eu-ES` | no | no | no |
| `fa-IR` | `fa-IR` | no | no | no |
| `gl-ES` | `gl-ES` | yes | yes | yes |
| `hu-HU` | `hu-HU` | no | no | no |
| `pl-PL` | `pl-PL` | no | no | no |
| `ru-RU` | `ru-RU` | no | no | no |
| `sv-SE` | `sv-SE` | no | no | no |
| `tr-TR` | `tr-TR` | no | no | no |
| `uk-UA` | `uk-UA` | yes | yes | no |

## How a tag selects a list

1. The engine puts the tag in standard form with [`linguatag`](https://pypi.org/project/linguatag/). A language that CLDR folds into a macrolanguage, such as `cmn`, takes the macrolanguage tag.
2. It takes the list with the same tag.
3. Without one, it takes the closest list within the default distance of `linguatag.closest_lang`. For example, `en-AU` uses `en-US`.
4. Without a close list, it raises `ValueError`.

## Add or correct a list

A list is the file `ovos_yes_no/locale/<tag>/yesno.json`. The engine loads every such file when you create it. You can translate the lists in [OVOS Localize](https://openvoiceos.github.io/ovos-localize/), or edit the file in a pull request.

The file has the keys `yes` and `no`, and optionally `neutral_yes` and `neutral_no`. The [matching page](matching.md#the-word-lists) says when each list counts. Obey these rules for each entry:

- An entry is a regular expression. Escape a character such as `.` when you mean the character itself.
- The text that an entry matches starts and ends with a letter or a digit. The engine matches entries between word boundaries.
- Do not write a single letter from `a` to `z` as a separate word inside an entry. The engine can remove such a word from the reply, and then the entry does not match.
- Write each `neutral_no` entry as plain words, because the double negative rule reads it as plain text.
- Capital letters in words have no effect, because the engine changes entries and replies to lower case. Do not use an escape with a capital letter, such as `\S` or `\W`. In lower case it has a different meaning. Write a set such as `[^ ]` instead.

Test the double negatives of the language, because their word order differs between languages. Put test sentences in `tests/test_sentences_<code>.json`, under the keys `yes`, `no` and `null`. Load them in a `tests/test_yn_<code>.py` module.

---
[← Prev](matching.md) · [Home](index.md)
