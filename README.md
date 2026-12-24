# ovos-yes-no-plugin

<!-- agent-hint
covers: what the plugin does, how to install it, the mycroft.conf setting, one Python example
source: ovos_yes_no/__init__.py, pyproject.toml, tests/test_sentences_en.json
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

[![PyPI version](https://badge.fury.io/py/ovos-yes-no-plugin.svg)](https://badge.fury.io/py/ovos-yes-no-plugin)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Build Tests](https://github.com/OpenVoiceOS/ovos-YesNo-plugin/actions/workflows/build-tests.yml/badge.svg)](https://github.com/OpenVoiceOS/ovos-YesNo-plugin/actions/workflows/build-tests.yml)

This [OpenVoiceOS](https://openvoiceos.org) plugin reads the reply to a yes/no question. It answers `True` for yes, `False` for no, and `None` when it finds no answer word. It matches the reply against word lists for each language.

## Install

```bash
uv pip install --prerelease=allow ovos-yes-no-plugin
```

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS. The command allows prereleases because the package needs a prerelease of `ovos-plugin-manager`. This documentation describes the prereleases of the package.

In OpenVoiceOS, skills reach the plugin through `ask_yesno()`. `ovos-workshop` 9.10.3a1 and later use this plugin by default. The stable `ovos-workshop` 8.0.0 uses a different package, `ovos-solver-yes-no-plugin`.

## Configuration

The engine reads no configuration key. One `mycroft.conf` key selects the plugin that `ask_yesno()` loads:

```json
{
  "skills": {
    "ask_yesno_plugin": "ovos-yes-no-plugin"
  }
}
```

| Key | Default | Effect |
|---|---|---|
| `skills.ask_yesno_plugin` | `ovos-yes-no-plugin` | The `opm.agents.yesno` plugin that `ask_yesno()` loads |

A skill can override the key in its own settings. See [Use the plugin](docs/usage.md#select-the-plugin).

## Example

```python
from ovos_yes_no import HeuristicYesNoEngine

engine = HeuristicYesNoEngine()

engine.yes_or_no("Do you want to continue?", "yes", lang="en-US")  # True
engine.yes_or_no("Do you want to continue?", "no way", lang="en-US")  # False
engine.yes_or_no("Do you want to continue?", "beans", lang="en-US")  # None
engine.yes_or_no("Do you want to continue?", "it's not a lie", lang="en-US")  # True
engine.yes_or_no("Do you want to continue?", "yes, but actually, no", lang="en-US")  # False

engine.yes_or_no("Queres continuar?", "não é mentira", lang="pt-PT")  # True
engine.yes_or_no("Tu veux continuer ?", "c'est affirmatif", lang="fr-FR")  # True
engine.yes_or_no("Willst du weitermachen?", "ich glaube nicht", lang="de-DE")  # False
```

## Documentation

| Page | What you get there |
|---|---|
| [Use the plugin](docs/usage.md) | `ask_yesno()` in a skill, the Python class, the errors |
| [How it decides](docs/matching.md) | The matching rules, with replies and answers, and the limits |
| [Languages](docs/languages.md) | The word list for each language tag, and how to edit a list |
| [OVOS technical manual: agent plugins](https://openvoiceos.github.io/beta-technical-manual/agent-plugins/) | Where the yes/no engine sits among the OVOS agent plugin types |

## License

[Apache 2.0](LICENSE)
