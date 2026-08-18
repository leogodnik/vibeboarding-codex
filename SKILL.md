---
name: vibeboarding
description: "Start a brand-new project for someone who is not a programmer. Asks a plain-language interview in the user's own language — what they want to build, what they plan after that, who will use it and with what rights, where the data comes from and how many sources there are, where the project will live, how they want to launch it, where their data should be kept and what the project should be made on — those last two offered as two plain options each, with one marked as the recommendation — and what it should look like, then says in plain words what it is about to build and waits for a go-ahead, or writes that plan to a file for a later session, and builds a working project plus a short AGENTS.md, a plain-language cheat sheet, and a safe sandbox setting. Use ONLY when explicitly starting a new project from scratch; invoke manually with $vibeboarding."
---

# VIBEBOARDING

An interview-driven bootstrap for a user who is not a programmer: ask plain-language questions, then build a working project for them. Manual-only: it is invoked by name, `$vibeboarding`, and never starts on its own — `agents/openai.yaml` sets `allow_implicit_invocation: false` for exactly that reason. Everything the user sees and every file you generate is in the language picked at Step 0; these instructions stay in English.

The interview asks more than it strictly needs to build something. That is deliberate: this skill buys its answers with questions, never with restrictions on what may be built. Never narrow the project to avoid asking — ask, then build what the answers actually call for.
