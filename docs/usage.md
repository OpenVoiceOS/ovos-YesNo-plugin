# Use the plugin

<!-- agent-hint
covers: ask_yesno in a skill, plugin selection, the Python class, the plugin manager loader, errors
source: ovos_yes_no/__init__.py, pyproject.toml, tests/test_sentences_en.json
generated: no
verify: python3 docs/check_examples.py
see: docs/matching.md, docs/languages.md
-->

This page shows how a skill or a Python program asks the engine what a reply means.

## In a skill

```python
from ovos_workshop.skills import OVOSSkill


class MySkill(OVOSSkill):
    def handle_delete(self, message):
        answer = self.ask_yesno("confirm.delete")
        if answer == "yes":
            self.speak_dialog("deleted")
        elif answer == "no":
            self.speak_dialog("cancelled")
        else:
            self.speak_dialog("not.understood")
```

`ask_yesno()` belongs to `ovos-workshop`. The dialog names in the example are files of your skill. The method does these steps:

1. It speaks the dialog and waits for the reply.
2. It gives the reply and the language of the session to the engine.
3. It returns one of the values in the table.

| Engine answer | `ask_yesno()` returns |
|---|---|
| `True` | `"yes"` |
| `False` | `"no"` |
| `None` | The reply text |
| No reply to read | The empty reply, or `None` |

## Select the plugin

`ask_yesno()` takes the plugin name from the first of these places that has a value:

1. `ask_yesno_plugin` in the `settings.json` of the skill.
2. `skills.ask_yesno_plugin` in `mycroft.conf`.
3. The default, `ovos-yes-no-plugin`.

Use this `settings.json` to give one skill a different plugin. Replace the value with the name of an installed plugin:

```json
{
  "ask_yesno_plugin": "my-yesno-plugin"
}
```

When the named plugin does not load, the skill logs an error and uses `HeuristicYesNoEngine` from this package.

The default name needs `ovos-workshop` 9.10.3a1 or later. The stable `ovos-workshop` 8.0.0 uses `ovos-solver-yes-no-plugin` and does not read these keys.

## In Python

```python
from ovos_yes_no import HeuristicYesNoEngine

engine = HeuristicYesNoEngine()
engine.yes_or_no("Do you want to continue?", "I disagree", lang="en-US")  # False
```

`yes_or_no(question, response, lang=None)` returns `True`, `False` or `None`.

| Argument | Type | Meaning |
|---|---|---|
| `question` | `str` | The question. The engine does not read it. |
| `response` | `str` | The reply to read. |
| `lang` | `str` | The language tag of the reply. Without it, the engine uses `en-US`. |

The constructor accepts a `config` dictionary. The engine reads no key from it, so a `lang` key there does not change the default of `yes_or_no()`. Pass `lang` in each call.

## Through the plugin manager

```python
from ovos_plugin_manager.agents import load_yesno_plugin

engine = load_yesno_plugin("ovos-yes-no-plugin")()
engine.yes_or_no("Shall I set a reminder?", "I agree", lang="en-US")  # True
```

The package registers one entry point:

| Group | Name | Class |
|---|---|---|
| `opm.agents.yesno` | `ovos-yes-no-plugin` | `ovos_yes_no:HeuristicYesNoEngine` |

## Errors

The engine raises `ValueError` when no word list is close enough to the language tag. The message holds the list of the loaded tags. `ask_yesno()` does not catch this error. See [Languages](languages.md) for the tags that have a list.

---
[← Prev](index.md) · [Home](index.md) · [Next →](matching.md)
