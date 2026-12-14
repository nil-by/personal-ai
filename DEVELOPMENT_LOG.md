# Development log

This log was initially prepared on 9 December 2026 from the project session records and updated on 14 December 2026. Entries before the first Git commit are retrospective, not historical commits.

## Day 0 | 26 November 2026

- Established project folders and verified Python availability and execution on macOS.
- Revised the learning plan to account for prior CS50P experience.

## Day 1 | 30 November to 6 December 2026

- Completed seven guided Python challenges covering variables, input, conditions, loops, functions, lists, dictionaries and exception handling.
- Built the initial rule based chatbot with temporary conversation history, factual memory and calculator commands.
- First submitted scores: 35/45; corrected scores: 45/45 with assistance. Some first submissions also followed teaching or debugging guidance; these are not independent mastery scores.
- Key lessons: conditional chains, loop execution, function return behaviour and handling invalid input.
- Saved the initial prototype as `personal_ai_v001.py`.

## Day 1.5 | 9 December 2026

- Verified Git installation and initialized a repository scoped to the source code folder.
- Configured a GitHub noreply commit email and created initial ignore rules.
- Reviewed the saved Python source for privacy and ran scripted conversation, memory and calculator scenarios in an assistant execution environment. All three scenarios exited successfully with expected outputs. Full testing on the target Mac remains pending.
- Prepared public project documentation with AI assistance disclosure.
- Published the public repository on 9 December 2026 using GitHub Desktop. The first commit (`a59b1d2`) contains the initial prototype, README, development log and ignore rules. No earlier commits are claimed.

## Day 2 | 10 to 13 December 2026

- Completed guided exercises on text file handling, JSON serialization and retrieval, and persistent factual memory. First submitted scores: 18/20; corrected scores: 20/20. The exercises followed instruction and, where needed, corrective guidance.
- Corrected a closed file reference in the first exercise and learned why relative paths depend on the working directory.
- Added `pathlib` based file location, startup loading with a `FileNotFoundError` fallback, and immediate JSON saving when facts are created or updated. Moved the success message after the write following code review.
- The author reported successful restart testing. The updated code passed assistant inspection; comprehensive regression testing has not yet been performed for this revision.
- Reviewed the visible GitHub Desktop changes: only the Python source was listed before documentation updates, and the private JSON memory file was absent. No personal values were visible in the reviewed diff.
- Conversation history remains temporary. Corrupted JSON, failed writes and encryption are not yet implemented. Published version 0.2 on 13 December 2026 in commit `6155c4a`.

## Day 3 | 14 December 2026

- Completed persistent conversation history and invalid JSON handling challenges, scoring 15/15 on first submissions after instruction.
- Added startup loading and immediate saving of ordinary messages to `convo_memory.json`, preserving capitalization, order and duplicates while excluding special commands.
- Added separate corruption warnings and safe startup termination for both memory files without overwriting either file.
- The assistant tested a reconstructed copy of the submitted code in disposable directories: malformed JSON in each file triggered the correct warning and exit, with both files unchanged. Missing files, restart persistence, repeated messages, factual recall, calculator division by zero and command exclusion also passed. These tests do not establish full regression coverage or verify the exact saved Mac file.
- Memory files remain unencrypted. Incorrect JSON data types and failed writes remain unhandled. Publication of version 0.3 is pending.

## Next development milestone

Improve storage reliability and data validation, and prepare for database storage. Continue reviewing all selected files before publication.
