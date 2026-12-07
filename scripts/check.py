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


# Шесть строк, которых не должно остаться нигде в скилле. Единственное место, где они
# стоят по делу, — PORTING.md, левая колонка карты расхождений.
CLAUDISMS = [
    "CLAUDE.md",
    ".claude/",
    "AskUserQuestion",
    "settings.local.json",
    "/vibeboarding:start",
    "Bash(",
]

# Сам check.py не сканируется: он содержит эти строки как образцы поиска.
# PORTING.md не сканируется по существу дела, .gitignore и docs/ — не часть скилла.
SCANNED = [
    "SKILL.md",
    "README.md",
    "agents/openai.yaml",
    "references/templates.md",
    "references/scaffolds.md",
]


def scan(root):
    found = []
    for rel in SCANNED:
        path = pathlib.Path(root) / rel
        if not path.is_file():
            continue
        for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for needle in CLAUDISMS:
                if needle in line:
                    found.append(f"{rel}:{line_no} — {needle}")
    return found


if len(sys.argv) == 3 and sys.argv[1] == "--scan":
    hits = scan(sys.argv[2])
    for hit in hits:
        print("✖ " + hit)
    print(f"\nНАЙДЕНО КЛОДИЗМОВ: {len(hits)}")
    sys.exit(1 if hits else 0)

REQUIRED_FILES = [
    "SKILL.md",
    "agents/openai.yaml",
    "PORTING.md",
    "LICENSE",
    ".gitignore",
    "references/templates.md",
    "references/scaffolds.md",
    "README.md",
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
# Codex это поле игнорирует, но Kimi Code видит скиллы в ~/.agents/skills и без него
# запускает скилл сам, по обычной фразе пользователя.
check(re.search(r"^disable-model-invocation:\s*true\s*$", front, re.M) is not None,
      "SKILL.md: disable-model-invocation: true (для Kimi, который тоже видит этот скилл)")

porting = read("PORTING.md")
for needle in CLAUDISMS:
    check(needle in porting,
          f"PORTING.md: в карте расхождений есть строка про {needle}")

hits = scan(ROOT)
check(not hits, "клодизмов нет ни в одном файле скилла")
for hit in hits:
    print("   " + hit)

for anchor in ["## Language policy", "## Interview rules", "## Question format"]:
    check(re.search(rf"^{re.escape(anchor)}", skill, re.M) is not None,
          f"SKILL.md: есть раздел «{anchor}»")
check("AskUserQuestion" not in skill, "SKILL.md: виджета выбора больше нет")

for anchor in ["## Step 0", "## Step 1", "## Step 2", "## Step 3", "## Step 4"]:
    check(re.search(rf"^{re.escape(anchor)}", skill, re.M) is not None,
          f"SKILL.md: есть раздел «{anchor}»")
# Ищутся именно следы виджета. Просто «picker» искать нельзя: «a period picker» — это
# часть интерфейса, которую пользователь заказал, и она остаётся в шагах 16 и Verification.
for ghost in ["Picker,", "picker holds", "the picker", "a picker"]:
    check(ghost not in skill, f"SKILL.md: не осталось следов виджета — «{ghost}»")

for anchor in ["## Step 5", "## Step 6", "## Step 7", "## Step 8", "## Step 9"]:
    check(re.search(rf"^{re.escape(anchor)}", skill, re.M) is not None,
          f"SKILL.md: есть раздел «{anchor}»")
check("слот" not in skill and "slots are taken" not in skill and "slot is free" not in skill,
      "SKILL.md: механики занятых слотов не осталось")

for anchor in ["## Step 10", "## Step 11", "## Step 12", "## Step 13", "## Step 14"]:
    check(re.search(rf"^{re.escape(anchor)}", skill, re.M) is not None,
          f"SKILL.md: есть раздел «{anchor}»")
check("AGENTS.md" in skill, "SKILL.md: память проекта называется AGENTS.md")

for anchor in ["## Step 15", "## Step 16",
               "## Saving the plan instead of building", "## Now and later"]:
    check(re.search(rf"^{re.escape(anchor)}", skill, re.M) is not None,
          f"SKILL.md: есть раздел «{anchor}»")
check(".codex/config.toml" in skill, "SKILL.md: настройки песочницы называются .codex/config.toml")

for anchor in ["## Tone rules", "## Generation", "## Verification", "## Final report"]:
    check(re.search(rf"^{re.escape(anchor)}", skill, re.M) is not None,
          f"SKILL.md: есть раздел «{anchor}»")
check("financialpostpunk" not in skill,
      "SKILL.md: финальный отчёт заканчивается делом, без телеграм-канала")
report = skill.split("## Final report", 1)[-1]
check("trust" in report,
      "SKILL.md: в финальном отчёте есть фраза про доверие к папке")

check("Claude" not in skill and "Клод" not in skill,
      "SKILL.md: агент везде называется Codex")

templates = read("references/templates.md")
for anchor in ["## AGENTS.md", "## Cheat sheet", "## Sandbox", "## Plan file"]:
    check(re.search(rf"^{re.escape(anchor)}", templates, re.M) is not None,
          f"templates.md: есть раздел «{anchor}»")
check('approval_policy = "on-request"' in templates,
      "templates.md: approval_policy = on-request")
# on-failure обязан быть назван — как запрет — и не должен быть задан как значение.
check("on-failure" in templates,
      "templates.md: есть прямой запрет на устаревшее on-failure")
check(re.search(r'^approval_policy\s*=\s*"on-failure"', templates, re.M) is None,
      "templates.md: on-failure нигде не задан как значение")
check('sandbox_mode = "workspace-write"' in templates,
      "templates.md: sandbox_mode = workspace-write")
check("financialpostpunk" not in templates,
      "templates.md: шпаргалка заканчивается делом, без телеграм-канала")
check("Claude" not in templates and "Клод" not in templates,
      "templates.md: агент везде называется Codex")
check(not (ROOT / "AGENTS.md").is_file(),
      "в корне репозитория нет AGENTS.md — иначе Codex примет его за инструкции к этому репозиторию")

readme = read("README.md")
check("~/.agents/skills/vibeboarding" in readme,
      "README.md: есть путь установки")
check("$vibeboarding" in readme, "README.md: есть команда запуска")
check("@financialpostpunk" in readme, "README.md: есть упоминание телеграм-канала")

scaffolds = read("references/scaffolds.md")
for anchor in ["## Single file", "## Real app", "## Design reference",
               "## Version control", "## Launch and verify", "## Never add"]:
    check(re.search(rf"^{re.escape(anchor)}", scaffolds, re.M) is not None,
          f"scaffolds.md: есть раздел «{anchor}»")
check("git init" in scaffolds, "scaffolds.md: каркас создаёт историю изменений")
check("before the project is built" in scaffolds,
      "scaffolds.md: история изменений поднимается до сборки, а не после")
for line in [".codex/config.toml", "!.env.example", "*-service-account.json",
             "credentials.json"]:
    check(line in scaffolds, f"scaffolds.md: .gitignore закрывает {line}")
check("Claude" not in scaffolds and "Клод" not in scaffolds,
      "scaffolds.md: агент везде называется Codex")

check(not any("plugin" in text.lower() or "плагин" in text.lower()
              for text in (skill, templates, scaffolds, readme)),
      "нигде не осталось слова «плагин» — это скилл, а не плагин")

print()
if errors:
    print(f"ПРОВАЛЕНО: {len(errors)}")
    sys.exit(1)
print("ВСЁ ХОРОШО")
