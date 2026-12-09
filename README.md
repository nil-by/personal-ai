# Personal AI

A personal AI development and learning project, started on 26 November 2026. The long term goal is a private, extensible assistant with persistent memory, language model integration, and voice interaction.

## Current prototype

Version 0.1 is a rule based Python chatbot, not a language model. It supports greetings, conversation history, factual memory, and a calculator with exception handling. Memory is temporary and disappears when the program exits.

## Run locally

Requires Python 3.9 or later for the current prototype. No external packages are required.

```bash
python3 personal_ai_v001.py
```

Commands: `hello`, `how are you`, `history`, `remember`, `recall`, `calculate`, and `bye`. Commands and factual memory keys are case insensitive. Ordinary messages and stored values retain their original capitalization.

## Roadmap

- Persistent memory using JSON, followed by database storage.
- Language model integration and configurable personality.
- Private interfaces for desktop and mobile.
- Voice interaction and eventual speaker integration.

## Development and AI assistance

This is a learning project. The initial chatbot was written by the project author during guided Python exercises, with ChatGPT providing instruction, hints, debugging assistance, code review, and some direct corrections. ChatGPT also assisted with documentation and repository setup. The development log distinguishes completed work from planned work.

## Privacy

Only reviewed source code and public documentation belong in this repository. Personal memory, conversations, credentials and private project records must remain outside it. The ignore rules are an additional safeguard, not a guarantee of privacy.

See [DEVELOPMENT_LOG.md](DEVELOPMENT_LOG.md) for progress.
