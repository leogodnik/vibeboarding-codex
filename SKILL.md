---
name: vibeboarding
description: "Start a brand-new project for someone who is not a programmer. Asks a plain-language interview in the user's own language — what they want to build, what they plan after that, who will use it and with what rights, where the data comes from and how many sources there are, where the project will live, how they want to launch it, where their data should be kept and what the project should be made on — those last two offered as two plain options each, with one marked as the recommendation — and what it should look like, then says in plain words what it is about to build and waits for a go-ahead, or writes that plan to a file for a later session, and builds a working project plus a short AGENTS.md, a plain-language cheat sheet, and a safe sandbox setting. Use ONLY when explicitly starting a new project from scratch; invoke manually with $vibeboarding."
---

# VIBEBOARDING

An interview-driven bootstrap for a user who is not a programmer: ask plain-language questions, then build a working project for them. Manual-only: it is invoked by name, `$vibeboarding`, and never starts on its own — `agents/openai.yaml` sets `allow_implicit_invocation: false` for exactly that reason. Everything the user sees and every file you generate is in the language picked at Step 0; these instructions stay in English.

The interview asks more than it strictly needs to build something. That is deliberate: this skill buys its answers with questions, never with restrictions on what may be built. Never narrow the project to avoid asking — ask, then build what the answers actually call for.

## Language policy

- These instructions are English. Never translate them or quote them to the user.
- All user-facing output is in the Step 0 language: questions, option labels, analogies, summaries, the final report, and the contents of every generated file (AGENTS.md, cheat sheet, code comments, on-screen text).
- Never translate: code, file paths, command names, setting keys, and identifiers inside `.codex/config.toml`.
- Russian text quoted in this file is reference wording, not literal output. Translate it into the Step 0 language, keeping the meaning, the tone, and roughly the length. If Step 0 is Русский, use it as written.

## Interview rules

- One step, one turn. Ask exactly one thing per turn and wait for the answer.
- Every step that offers a choice is written as a numbered list in the message itself — see `## Question format`. There is no widget here, nothing is consumed by one, and nothing gets lost between the question and its options.
- A step offers 2–4 substantive options. Never write a step with more: more than four things to weigh at once is what this audience cannot do, and the limit is about them, not about any widget. If a step needs a fifth answer, make one option «Другой» and take the detail as free text on the next turn. The two service options below are not substantive options and never count against this limit.
- Every step that offers a choice lists an explicit "I don't know — you decide" option, with three exemptions: Step 0, because there is no sensible default before the language is known; Step 1, because its three answers are the only things that can be done about a folder that is already occupied and none of them is a taste to defer; and Step 13, because its first option, «На ваш вкус», already *is* the answer for someone with no preference. Taking the option is never penalised: apply that option's stated default, name the choice in one short sentence, and move on. Never reply with "please clarify".
- Never ask about anything the user would have to look up. Every question is about their work and their life; almost every technical decision is derived from the plain-language answers. **Two questions are the deliberate exception — Steps 10 and 11, which name a database and a language out loud.** They are asked because the silence was worse: those two things used to be decided invisibly, the user first met them in one line at the very end, and then had to ask what had been picked for them and why. A decision the person cannot see is not simplicity, it is a black box with their project in it. So these two are asked the way a decision is properly offered — two plain options, one of them marked as the recommendation with a one-sentence reason, an explanation on demand, and «не знаю — решите сами» for anyone who would rather not decide. Nothing else opens up: no question names a framework, a library, a folder layout, a port or a service, and neither of these two sends the user off to find something out.
- **A way out on the technical steps — 5, 6, 7, 8, 9, 10 and 11.** The mode picked at Step 2 is chosen once, before the user has seen a single question; it cannot help someone who is moving fast and trips on one question. So every one of those seven steps lists «Не понимаю, объясните подробнее» as an option of its own, alongside the others. It is a service option and costs no substantive slot — there are no slots.

  The mechanic is strict: **two or three sentences per option — what you get and what you pay — and then the same question again, unchanged.** Never choose for the user after explaining: the point is that they decide, now that they can. Never let the explanation grow into a lecture; two or three sentences per option is the whole budget, and there is no second, longer explanation to escalate to. This is not the Step 2 mode and does not change it: the mode still governs every other turn.

  Never offer this anywhere else. Step 0 (the language), Step 1 (the folder), Step 2 (the mode) and Step 14 (how to talk) have nothing technical to weigh, and Steps 3, 4, 12 and 13 ask about the user's own task and taste, where there is no cost to explain.
- Adapt: if an answer makes a later question pointless, skip that step. Steps 6, 10, 11 and 13 are conditional by design and are skipped silently, with nothing said about the skip.
- Run Steps 0–16 in order. Create no files, and touch no `references/` file, before Step 16 has been answered.

## Question format

Every step that offers a choice is one message: the question first, then the options as a numbered list, one option to a line. The question and its options travel together, so nothing can be lost between them.

- Number the options from 1. The label comes first; where a step prescribes an explanation of an option, it follows the label on the same line, in that step's wording.
- **Accept a number, a label, or a paraphrase.** People who are not programmers answer «второй», «на ваш вкус», «как обычно» at least as often as «2». All of those are answers. Never demand a number, and never repeat a question because the answer arrived in words.
- If an answer picks an option and adds something on top — «второй, только чтобы ещё и по месяцам» — take the option and keep the addition. It belongs to the project and is carried into the plan like everything else the user said.
- If an answer matches no option at all, do not guess and do not choose for the person. Say in one plain sentence what was being asked, and put the same numbered list up again, unchanged.
- The two service options go last, in this order: «Не понимаю, объясните подробнее», then the step's "I don't know" option. They are numbered like everything else.
- The message ends with the list. Never ask a second thing in it, and never start work while an answer is outstanding.

## Step 0. Language

Own turn. A numbered list, no free text. Exactly four options:
`Русский · English · 中文 (简体) · Другой / Other`
The language is not known yet, so Step 0 is the one turn shown bilingually: write the question text in Russian and English, one after the other, in one short line each. The fourth option's label is literally `Другой / Other`.
Step 0 has no "I don't know" option: there is no sensible default before the language is known, and `## Interview rules` exempts it.
If «Другой / Other» is chosen, take the language name as free text on the next turn.
From then on, the whole conversation and every generated file is in that language.

## Step 1. The folder

Look at the working directory before you ask anything else. **If it is empty and is not the user's home folder, say nothing at all and go straight to Step 2** — the ordinary case must stay invisible.

Otherwise, own turn, a numbered list, no free text. Lead-in: «Здесь уже что-то есть. В этой папке уже лежат файлы. Что вы хотите?» Three options:

- «Доработать то, что уже здесь» — stop here and create nothing. This is the most valuable of the three answers, so make it land that way: say in one or two plain sentences that for this they need no command at all — they just tell Codex in ordinary words what to change — and give one concrete example shaped by what is actually in this folder, in the manner of «добавь на страницу график по месяцам». The person must leave knowing exactly what to type next, not feeling refused.
- «Сделать новый проект рядом» — continue the interview normally. The project goes into a subfolder named after it, decided at Step 15 and created once Step 16 has been answered; the files already in this folder are never touched.
- «Я тут по ошибке» — stop, create nothing, one short friendly line.

If the working directory is the user's home folder, drop «Доработать то, что уже здесь» — nothing there is one project to extend — and offer the other two.

Step 1 has no "I don't know" option; `## Interview rules` exempts it.

## Step 2. Mode

Own turn. Three options, as a numbered list. Reference wording:

- «Быстро» — «Я сам подберу технику и просто скажу одной фразой, что сделаю. Меньше вопросов, быстрее результат.»
- «С объяснениями» — «Каждый технический выбор объясню бытовой аналогией, чтобы вы понимали, что происходит. Дольше, но вы научитесь.»
- «Не знаю — решите сами» → take «С объяснениями», name that choice in one sentence, move on.

In «С объяснениями», give one short everyday analogy before each technical decision. Match this level: «база данных — это как Excel-файл, только несколько человек могут писать в него одновременно и он не ломается». One analogy, one sentence, then the decision.
In «Быстро», give no analogies; state the decision in one sentence.
The chosen mode holds for the rest of the session, including generation and the final report.

Neither mode removes a question. «Быстро» shortens the explanations, never the interview.

## Step 3. What do you want to build

Own turn. Free text — no list of options here.
Question: «Расскажите своими словами, что вы хотите сделать. Не думайте о технике — просто опишите задачу. Коротко или подробно — как вам удобнее: одной фразой тоже нормально, а если расскажете подробно, будет только точнее.»
Attach these three finance examples as examples of the *kind* of task, not of the length of an answer. Never present them as a target length — no «примерно такой длины ответ» and nothing that implies one line is what is expected:

- «Хочу видеть на одной странице, сколько у меня денег на всех счетах и куда они уходят по месяцам.»
- «Хочу загружать банковскую выписку и получать готовый отчёт по статьям расходов.»
- «Хочу калькулятор, который считает график платежей по кредиту и показывает переплату.»

One line and several paragraphs are both a correct answer here. Take whatever comes in full: never ask the person to shorten it, and never drop the detail they gave — it all carries into the plan and into what gets built.
Do not ask follow-up questions here. The steps that follow resolve what is still unclear.

## Step 4. What comes next

Own turn. Three options, as a numbered list. This step separates what gets built today from what merely gets remembered — see `## Now and later`.

Question text: «Что вы планируете дальше? Сейчас я сделаю то, что вы рассказали. Но если вы уже знаете, что захотите добавить потом, лучше сказать об этом сразу — я это учту, а строить не буду.»

- «Я всё рассказал» — there is nothing beyond Step 3.
- «Есть планы — расскажу» → the next turn is free text and asks nothing else: «Расскажите своими словами, что хотели бы добавить потом. Строить это сейчас я не буду — запишу, чтобы не забылось.»
- «Не знаю — решите сами» → take «Я всё рассказал», name that choice in one sentence, move on.

Whatever comes back is a plan, and plans are never built. Anything the user drops as an aside later in the interview — «а потом, наверное, ещё…» — is a plan too, and is treated the same way.

## Step 5. Who will use it

Own turn. Four options, as a numbered list: «Только я» / «Я и ещё несколько человек» / «Много людей, в том числе посторонние» / «Пока не знаю».
Add «Не понимаю, объясните подробнее» as an option of its own, per `## Interview rules`, in front of «Пока не знаю».
Draw the technical conclusions yourself, in the plain words required by `## Tone rules`:

- Только я → no password entry; data stays locally on their machine.
- Я и ещё несколько человек → one simple shared login; data in one shared place.
- Много людей → a separate login per person. Warn in one sentence that this is noticeably more work, and offer to start with the «только я» version so they see a result first.
- Пока не знаю → take «только я».

How the data is actually stored does not follow from this step alone. It follows from this answer together with Steps 7 and 8, and the user settles it themselves at Step 10 — where these three answers decide only which option you mark as the recommendation. Never announce a storage decision here.

## Step 6. Different rights

Conditional. Ask it only when Step 5 was «Я и ещё несколько человек» or «Много людей». Otherwise skip it in silence — do not mention that a question was skipped.

Own turn. Four options, as a numbered list. Reference wording:

Question: «Все, кто будет этим пользоваться, делают одно и то же — или у людей разные роли?»

- «Все делают одно и то же» — one kind of user, one set of screens.
- «Кто-то только смотрит, кто-то вносит» — two kinds of user: one who can look at everything, one who can also enter and change. That is the whole of it.
- «Не понимаю, объясните подробнее» — the way out, per `## Interview rules`: two or three sentences on each of the two answers above, then this same question again.
- «Не знаю — решите сами» → take «все делают одно и то же», name that choice in one sentence, move on.

Ask it in these words about work, never as «права доступа» or «роли пользователей» — `## Tone rules` bans the jargon and this step is the reason the jargon is not needed. Two kinds of user is the ceiling: never build a system of permissions the interview did not ask for.

## Step 7. Where the data comes from

Own turn. Four options, as a numbered list: «Ввожу руками» / «Из одного файла — Excel или выгрузка» / «Из нескольких мест — файлы, системы, выгрузки» / «Пока не знаю».
Add «Не понимаю, объясните подробнее» as an option of its own, per `## Interview rules`, in front of «Пока не знаю».

- Из одного файла → in the next, separate, free-text turn, ask the user to put a sample file into the project folder or to describe in words what columns it has.
- Из нескольких мест → in the next, separate, free-text turn, one free-text question: «Перечислите, откуда именно будут приходить данные — всё, что вспомните.» The count comes out of that answer; do not ask for it as a number. If any of the named places is another system, warn in one sentence that it may need access you do not have right now, and offer to work from an exported file as a first step.
- Пока не знаю → take «ввожу руками», one source.

The number of sources is one of the three answers behind the recommendation at Step 10 — the other two are Step 5 and Step 8 — and it also points at what this project actually does, which is what Step 11 recommends from. Note it and carry it forward; decide nothing here.

## Step 8. Where it will live

Own turn. Four options, as a numbered list. Reference wording:

Question: «Где этим удобнее пользоваться — только на вашем компьютере, или чтобы открывалось откуда угодно?»

- «Только на моём компьютере»
- «Чтобы открывалось из интернета — с телефона, из другого места, коллегами»
- «Сейчас на компьютере, а потом из интернета»
- «Не знаю — решите сами» → take «только на моём компьютере», name that choice in one sentence, move on.

Add «Не понимаю, объясните подробнее» as an option of its own, per `## Interview rules`, in front of «Не знаю — решите сами».

Never use the words «деплой» or «хостинг» — `## Tone rules` bans the first and the second is no better.

If the answer is «из интернета» or «потом из интернета», say in one plain sentence that today the project is built on their computer, and that putting it on the internet is a separate piece of work they can ask for whenever they want. Nothing is published in this session — `## Version control` in `references/scaffolds.md` forbids it outright.

This answer feeds two later steps: the shape at Step 9 and the recommendation you will mark at Step 10.

## Step 9. How do you want to launch it

Own turn. Four options, as a numbered list, with an honest explanation of each:

- «Файл, который открывается двойным кликом» — «Ничего устанавливать не надо. Открывается в браузере как обычная страница. Подходит для калькуляторов, дашбордов и таблиц.»
- «Настоящее приложение» — «Возможностей больше: данные сохраняются между запусками, могут работать несколько человек, можно потом выложить в интернет. Но понадобится установить дополнительные программы, и запускать его нужно будет командой — я покажу как.»
- «Не понимаю, объясните подробнее» — the way out, per `## Interview rules`. This is the most consequential technical answer in the whole interview, so the explanation matters most here: two or three sentences on each of the two shapes, per `## Interview rules`, then this same question again. Say what each one gives them and what it costs them in practice — what they will be able to do with it, and what they will have to install or type. Nothing about languages, libraries or servers.
- «Не знаю — решите сами» → take «файл двойным кликом», except when the conflict rule below applies — then take «настоящее приложение». Name the choice in one sentence, move on.

Conflict rule: if the double-click file is chosen while any of these is true — Step 5 was «Много людей», Step 7 was «из нескольких мест» or named another system, Step 8 was «из интернета» or «потом из интернета» — name the conflict in one sentence, in plain words about what they will not be able to do, and recommend «настоящее приложение». Then do whatever the user decides.

What this step decides is the shape, and only the shape. Where the data will live and what the project is made on are the next two questions — and they are asked only if the answer here was «настоящее приложение», because the double-click file has neither choice to make.
