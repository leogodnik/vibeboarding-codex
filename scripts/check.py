#!/usr/bin/env python3
"""Структурная проверка скилла VIBEBOARDING для Codex. Запуск: python3 scripts/check.py"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []


def check(cond, msg):
    print(("✓ " if cond else "✖ ") + msg)
    if not cond:
        errors.append(msg)


def read(rel):
    path = ROOT / rel
    return path.read_text(encoding="utf-8") if path.is_file() else ""


REQUIRED_FILES = [
    "SKILL.md",
    "agents/openai.yaml",
    "LICENSE",
    ".gitignore",
]
for rel in REQUIRED_FILES:
    check((ROOT / rel).is_file(), f"есть файл {rel}")

manifest = read("agents/openai.yaml")
check("display_name: VIBEBOARDING" in manifest, "openai.yaml: display_name = VIBEBOARDING")
check(re.search(r"^\s*allow_implicit_invocation:\s*false\s*$", manifest, re.M) is not None,
      "openai.yaml: allow_implicit_invocation: false")
try:
    import yaml
except ImportError:
    print("· PyYAML не установлен — разбор YAML пропущен, проверены только строки")
else:
    try:
        data = yaml.safe_load(manifest) or {}
        check(isinstance(data, dict), "openai.yaml: валидный YAML")
        check(data.get("policy", {}).get("allow_implicit_invocation") is False,
              "openai.yaml: allow_implicit_invocation — именно false, а не строка")
    except yaml.YAMLError as exc:
        check(False, f"openai.yaml: валидный YAML ({exc})")

skill = read("SKILL.md")
front_match = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
check(bool(front_match), "SKILL.md: есть YAML-фронтматтер")
front = front_match.group(1) if front_match else ""
check(re.search(r"^name:\s*vibeboarding\s*$", front, re.M) is not None,
      "SKILL.md: name = vibeboarding")
check(re.search(r"^description:\s*\S", front, re.M) is not None,
      "SKILL.md: есть description")

print()
if errors:
    print(f"ПРОВАЛЕНО: {len(errors)}")
    sys.exit(1)
print("ВСЁ ХОРОШО")
