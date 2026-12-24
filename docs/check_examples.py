"""Compare the examples and tables of the README and docs/ with the source files.

Standard library only. The package is not imported: sources are read as text, JSON, TOML or AST.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCALE = ROOT / "ovos_yes_no" / "locale"
TESTS = ROOT / "tests"
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL", "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]
ANSWER = {"yes": "True", "no": "False", "null": "None"}
CALL = re.compile(r'engine\.yes_or_no\("[^"]*", "([^"]*)", lang="([^"]+)"\)\s+# (True|False|None)')

errors = []
counts = {}


def check(ok, message, kind):
    counts[kind] = counts.get(kind, 0) + 1
    if not ok:
        errors.append(message)


def primary(tag):
    return tag.split("-")[0]


def rows_of(code):
    path = TESTS / f"test_sentences_{code}.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    return {sentence: ANSWER[key] for key, sentences in data.items() for sentence in sentences}


def known_wrong(code):
    path = TESTS / f"test_yn_{code}.py"
    if not path.is_file():
        return {}
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "KNOWN_WRONG":
            return {sentence: (ANSWER[key], str(got))
                    for (key, sentence), got in ast.literal_eval(node.value).items()}
    return {}


def answer_is_tested(tag, reply, answer, where):
    expected = rows_of(primary(tag)).get(reply)
    check(expected == answer and reply not in known_wrong(primary(tag)),
          f"{where}: {tag} {reply!r} -> {answer}, the tests give {expected}", "answers")


def table(page, name):
    text = (ROOT / page).read_text(encoding="utf-8")
    block = text.split(f"<!-- table: {name} -->\n", 1)[1].split("\n\n", 1)[0]
    return [[cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
            for line in block.splitlines()[2:]]


project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
(group, entries), = project["entry-points"].items()
(name, target), = entries.items()
module_tree = ast.parse((ROOT / "ovos_yes_no" / "__init__.py").read_text(encoding="utf-8"))
classes = {node.name for node in module_tree.body if isinstance(node, ast.ClassDef)}

for page in PAGES:
    where = page.relative_to(ROOT)
    text = page.read_text(encoding="utf-8")
    for block in re.findall(r"^```python\n(.*?)^```", text, re.S | re.M):
        for node in ast.walk(ast.parse(block)):
            if isinstance(node, ast.ImportFrom) and node.module == "ovos_yes_no":
                for alias in node.names:
                    check(alias.name in classes, f"{where}: ovos_yes_no has no {alias.name}", "imports")
        for line in block.splitlines():
            if "load_yesno_plugin(" in line:
                check(f'load_yesno_plugin("{name}")' in line, f"{where}: wrong plugin name: {line}", "entry point")
            if "yes_or_no(" in line:
                call = CALL.fullmatch(line.strip())
                check(call is not None, f"{where}: unreadable example: {line}", "example lines")
                if call:
                    answer_is_tested(call[2], call[1], call[3], where)

readme = (ROOT / "README.md").read_text(encoding="utf-8")
conf = json.loads(re.search(r"^```json\n(.*?)^```", readme, re.S | re.M)[1])
check(conf == {"skills": {"ask_yesno_plugin": name}}, "README.md: mycroft.conf block", "config")
check(f"| `skills.ask_yesno_plugin` | `{name}` |" in readme, "README.md: default in the key table", "config")

usage = (ROOT / "docs" / "usage.md").read_text(encoding="utf-8")
check(f"| `{group}` | `{name}` | `{target}` |" in usage, "docs/usage.md: entry point row", "entry point")

for tag, reply, answer, _ in table("docs/matching.md", "rules"):
    answer_is_tested(tag, reply, answer, "docs/matching.md")

documented = {tag: int(number) for tag, number, _ in table("docs/matching.md", "known-wrong-counts")}
actual = {}
for directory in LOCALE.iterdir():
    code = primary(directory.name)
    number = len(known_wrong(code))
    kab_test = TESTS / f"test_yn_{code}.py"
    if code == "kab":
        number = kab_test.read_text(encoding="utf-8").count("@pytest.mark.xfail")
    if number:
        actual[directory.name] = number
check(documented == actual, f"docs/matching.md: wrong-answer counts {documented} != {actual}", "known-wrong counts")

for tag, reply, got, correct in table("docs/matching.md", "known-wrong"):
    check(known_wrong(primary(tag)).get(reply) == (correct, got),
          f"docs/matching.md: known-wrong row {tag} {reply!r}", "known-wrong rows")

lists = {path.parent.name: json.loads(path.read_text(encoding="utf-8")) for path in LOCALE.glob("*/yesno.json")}
english = lists["en-US"]
list_rows = table("docs/matching.md", "lists")
check({row[0] for row in list_rows} == set(english), "docs/matching.md: list names", "lists")
for key, content, _ in list_rows:
    example = re.search(r"`([^`]+)`", content + "`")
    check(example is not None and example[1] in english.get(key, []), f"docs/matching.md: list row {key}", "lists")
rows = table("docs/languages.md", "languages")
for tag, used, neutral_yes, neutral_no, tested in rows:
    if used == "none":
        check(not any(primary(t) == primary(tag) for t in lists), f"languages: {tag} has a list", "languages")
        found = ["no", "no", "no"]
    else:
        check(used in lists and primary(used) == primary(tag), f"languages: {tag} -> {used}", "languages")
        data = lists.get(used, {})
        has_tests = (TESTS / f"test_sentences_{primary(used)}.json").is_file() or used == "kab-DZ"
        found = ["yes" if flag else "no" for flag in (data.get("neutral_yes"), data.get("neutral_no"), has_tests)]
    check([neutral_yes, neutral_no, tested] == found, f"languages: {tag} columns should be {found}", "languages")
tags = [row[0] for row in rows]
others = tags[len(LEADERS):]
check(tags[:len(LEADERS)] == LEADERS and others == sorted(others), "languages: row order", "languages")
missing = set(lists) - {row[1] for row in rows}
check(not missing, f"languages: lists without a row {missing}", "languages")

index = (ROOT / "docs" / "index.md").read_text(encoding="utf-8")
check(f"word lists for {len(lists)} languages" in index, f"docs/index.md: the count is {len(lists)}", "languages")

for error in errors:
    print(error)
print(", ".join(f"{kind}: {number}" for kind, number in counts.items()))
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
