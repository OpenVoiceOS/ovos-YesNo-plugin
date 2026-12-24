# How the engine decides

<!-- agent-hint
covers: the normalization steps, the order of the word lists, double negatives, known wrong answers
source: ovos_yes_no/__init__.py, tests/
generated: no
verify: python3 docs/check_examples.py
see: docs/languages.md
-->

This page gives the rules that turn a reply into `True`, `False` or `None`, and the cases that the rules get wrong.

## Replies and answers

Each row is a test sentence of the repository.

<!-- table: rules -->
| Tag | Reply | Answer | Rule that decides |
|---|---|---|---|
| `en-US` | `yes, but actually, no` | `False` | The last answer word decides |
| `en-US` | `no, but actually, yes` | `True` | The last answer word decides |
| `de-DE` | `in ordnung` | `True` | A `yes` entry |
| `de-DE` | `nicht in ordnung` | `False` | A `yes` entry inside a `no` entry does not count |
| `it-IT` | `non sono d'accordo` | `False` | A `yes` entry inside a `no` entry does not count |
| `en-US` | `it's not a lie` | `True` | Double negative |
| `pt-PT` | `não é mentira` | `True` | Double negative |
| `en-US` | `please` | `True` | A `neutral_yes` entry alone |
| `en-US` | `that's certainly undesirable` | `False` | `neutral_no` comes before `neutral_yes` |
| `en-US` | `beans` | `None` | No entry matches |

## The word lists

Each language has one `yesno.json` file with these lists. `neutral_yes` and `neutral_no` are optional.

<!-- table: lists -->
| List | Content | When it counts |
|---|---|---|
| `yes` | Direct yes words, such as `yeah` | Always, except inside a `no` entry |
| `no` | Direct no words, such as `nope` | Always |
| `neutral_no` | Words that imply a no, such as `wrong` | After a `no` entry, or when no `yes` or `no` entry matches |
| `neutral_yes` | Words that imply a yes, such as `sure` | Only when no `yes`, `no` or `neutral_no` entry matches |

## The steps

```mermaid
flowchart TD
    A[Reply] --> B[Normalize the text]
    B --> C{A yes or no entry matches?}
    C -->|yes| D{Which starts last?}
    D -->|yes entry| T[True]
    D -->|no entry| E{Double negative?}
    E -->|yes| T
    E -->|no| F[False]
    C -->|no| G{A neutral_no entry matches?}
    G -->|yes| F
    G -->|no| H{A neutral_yes entry matches?}
    H -->|yes| T
    H -->|no| N[None]
```

1. The engine selects the word lists for the language tag. See [Languages](languages.md).
2. It removes a single letter from `a` to `z`, in either case, that has white space on both sides. Of two such letters in a row, it removes only the first.
3. It collapses white space and changes the text to lower case.
4. For English, it replaces `don't` with `do not`.
5. It splits the text into words and punctuation, and joins the parts with spaces.
6. It finds the `yes` entries. It ignores a `yes` entry that is inside a `no` entry.
7. It finds the `no` entries. A `no` entry that starts at or after the last `yes` entry decides the answer.
8. A double negative changes that `no` to `True`. The reply holds the `no` word, at most one other word or punctuation mark, then a `neutral_no` entry.
9. Without a `yes` or `no` entry, a `neutral_no` entry gives `False`.
10. Without those, a `neutral_yes` entry gives `True`.
11. Otherwise the answer is `None`.

## Limits

- The engine knows only the words in the lists. It does not detect sarcasm or idioms.
- English expands only `don't`, written with a straight apostrophe. Other contractions, such as `isn't`, are not in the English `no` list.
- The double negative rule reads each `neutral_no` entry as plain text. An entry that is a pattern, such as each Catalan `neutral_no` entry, does not form a double negative.
- Some test sentences get a wrong answer.

The repository marks each wrong test sentence as an expected failure. This table counts them.

<!-- table: known-wrong-counts -->
| Tag | Sentences with a wrong answer | Test file |
|---|---|---|
| `it-IT` | 13 | [`test_yn_it.py`](../tests/test_yn_it.py) |
| `de-DE` | 7 | [`test_yn_de.py`](../tests/test_yn_de.py) |
| `nl-NL` | 12 | [`test_yn_nl.py`](../tests/test_yn_nl.py) |
| `kab-DZ` | 1 | [`test_yn_kab.py`](../tests/test_yn_kab.py) |
| `ca-ES` | 6 | [`test_yn_ca.py`](../tests/test_yn_ca.py) |

Some of these replies get the opposite answer:

<!-- table: known-wrong -->
| Tag | Reply | Engine answer | Correct answer |
|---|---|---|---|
| `it-IT` | `per favore non farlo` | `True` | `False` |
| `de-DE` | `er lügt nicht` | `False` | `True` |
| `nl-NL` | `hij liegt niet` | `False` | `True` |
| `ca-ES` | `no és mentida` | `False` | `True` |

---
[← Prev](usage.md) · [Home](index.md) · [Next →](languages.md)
