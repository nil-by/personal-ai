# Personal AI

A personal AI development and learning project, started on 26 November 2026. The long term goal is a private, extensible assistant with persistent memory, language model integration, and voice interaction.

## Current prototype

Version 0.2 is a rule based Python chatbot, not a language model. It supports greetings, conversation history, persistent factual memory, and a calculator with exception handling. Facts saved with `remember` are written to `personal_memory.json` and loaded automatically on startup. Existing facts can be updated. Conversation history remains temporary. The version label describes the prototype; the original script filename is retained.

The program uses `pathlib` to locate its memory file relative to the script, regardless of the working directory. A missing memory file starts an empty dictionary. Corrupted JSON and failed writes are not yet handled.

## Run locally

Requires Python 3.9 or later for the current prototype. No external packages are required.

```bash
python3 personal_ai_v001.py
```

Commands: `hello`, `how are you`, `history`, `remember`, `recall`, `calculate`, and `bye`. Commands and factual memory keys are case insensitive. Ordinary messages and stored values retain their original capitalization.

## Roadmap

- Extend JSON persistence to conversation history and improve storage reliability, followed by database storage.
- Language model integration and configurable personality.
- Private interfaces for desktop and mobile.
- Voice interaction and eventual speaker integration.

## Development and AI assistance

This is a learning project. The initial chatbot was written by the project author during guided Python exercises, with ChatGPT providing instruction, hints, debugging assistance, code review, and some direct corrections. ChatGPT also assisted with documentation and repository setup. The development log distinguishes completed work from planned work.

## Privacy

Only reviewed source code and public documentation should be published. The current prototype creates `personal_memory.json` locally beside the script; JSON files are excluded by the repository ignore rules. Private project records remain outside the repository folder. Memory files are not encrypted; use fictional data for testing and never commit personal conversations, facts or credentials. Ignore rules are an additional safeguard, not a guarantee of privacy.

See [DEVELOPMENT_LOG.md](DEVELOPMENT_LOG.md) for progress.
