# AGENTS.md – Leitstand (bloated example)

> Exercise file for the station «Rotstift». Cut it down to 30 lines or fewer.

## Welcome

Welcome to the Leitstand project! We are very happy that you are here.
You are a world-class senior software engineer with 20 years of experience.
You always write clean, elegant, maintainable, robust and scalable code.
Please always do your very best and think step by step.
Remember that quality is our highest value, together with speed.
Take a deep breath before you start.

## Project history

The project was started in spring 2024 as a spreadsheet macro.
In summer 2024 it was rewritten in Perl by a working student.
In 2025 the Perl version was replaced by a Java prototype that never shipped.
The Python version exists since early 2026.
The first plant that used it had three milling machines.
The name «Leitstand» was chosen in a team vote; the alternative was «Hallenblick».
The old wiki page is no longer available.
We once had a logo, but it was removed.
The original author has left the team.
There used to be a database; now there is a JSON file.

## General rules

- Follow best practices.
- Write clean code.
- Keep functions small, but do not create too many functions.
- Use meaningful names.
- Avoid bugs.
- Think about edge cases.
- Be careful.
- Code should be self-documenting.
- Add a comment to every function, every class and every non-trivial line.
- Do not write comments that repeat the code.
- Prefer simple solutions.
- Design for future extensibility in every module.
- Handle errors appropriately.
- Performance matters.
- Security matters.
- Readability matters most.

## VERY IMPORTANT

- IMPORTANT: YOU MUST NEVER PUSH TO `main`. NEVER. THIS IS CRITICAL!!!
- IMPORTANT: NEVER EVER READ THE `.env` FILE UNDER ANY CIRCUMSTANCES!
- YOU MUST ALWAYS RUN ALL TESTS AFTER EVERY SINGLE CHANGE, NO EXCEPTIONS!
- NEVER CHANGE A TEST. TESTS ARE SACRED.
- ALWAYS UPDATE THE TESTS WHEN THE BEHAVIOUR CHANGES.
- DO NOT BREAK ANYTHING!!!
- ALWAYS ASK BEFORE YOU DO ANYTHING.
- WORK AUTONOMOUSLY AND DO NOT BOTHER THE USER WITH QUESTIONS.

## Commands

```bash
python3 -m unittest            # must end with OK
python3 -m leitstand list
python3 -m leitstand show ORD-001
python3 -m leitstand summary
python3 -m leitstand import-runs data/sample_runs.csv
python3 -m leitstand serve
python3 tools/reset_data.py
npm run lint                   # lint the frontend
npm run build                  # build the frontend
docker compose up              # start the database
make deploy                    # deploy to staging
```

## Python

- Standard library only. Do not add dependencies.
- Use `requests` for HTTP calls and `pandas` for CSV files.
- Use type hints.
- Use f-strings.
- Use `pathlib` instead of `os.path`.
- Use `os.path` for compatibility with the old scripts.
- Format with black, line length 88.
- Line length is 120.
- Imports are sorted alphabetically.
- Do not use global variables.
- Do not use `print` for debugging.
- Use list comprehensions where they are readable.
- Python 2 compatibility is not required any more.

## Frontend

- Components live in `src/components`, one per file.
- Use named exports.
- Use the design tokens from `theme.ts`.
- ESLint must pass.
- Do not use inline styles.
- All texts go through the i18n helper.
- Storybook stories are required for new components.
- Use React Query for data fetching.

## Database

- Migrations live in `db/migrations`.
- Never edit an applied migration.
- Table names are plural, snake_case.
- Every table has `created_at` and `updated_at`.
- Use transactions for multi-step writes.

## Testing

- Run `python3 -m unittest`; the last line must be `OK`.
- Tests go in `tests/test_<module>.py` and use `tests/helpers.py` for data.
- Never read or write `data/plant.json` in tests.
- `data/plant.seed.json` and `data/sample_runs.csv` are fixtures. Do not edit them.
- Tests are important.
- Aim for 100 % coverage.
- Write one test per behaviour; do not test the standard library.
- Test every getter and setter.
- Mock everything.
- Avoid mocks.
- Tests should be fast.
- Tests should be thorough.
- Integration tests run against the staging database.

## Errors

- CLI errors: exit code 1 for unknown IDs, 2 for invalid data.
- Error messages are friendly.
- Log everything.
- Do not log too much.
- Use the logging framework from `common/logging`.

## Git

- Write good commit messages.
- Commit often.
- Squash everything into one commit.
- Branch names start with `feature/`, `bugfix/` or `hotfix/`.
- Link the Jira ticket in every commit.
- Rebase, never merge.
- Never rewrite history.

## Tickets

- Tickets live in Jira project LEIT.
- Move the ticket to «In Review» when you open a pull request.
- Estimate in story points.
- Time is booked on the ticket.

## Architecture

- `models.py` holds the data classes, `storage.py` loads and saves, `report.py` evaluates,
  `importer.py` reads machine logs, `cli.py` and `server.py` are the two front ends.
- We follow hexagonal architecture.
- We follow clean architecture.
- We keep it simple and avoid layers.
- Every module has an interface and an implementation.
- Use dependency injection everywhere.
- The microservices communicate over the message bus.

## Style of answers

- Be concise.
- Explain everything in detail.
- Use emojis to make answers friendlier.
- Do not use emojis.
- Always answer in English.
- Antworte immer auf Deutsch.

## Things that went wrong once

- In March somebody deleted the seed file. Do not do that.
- In April the import was slow. It is fine now.
- In May a test was flaky. It was fixed.
- In June the server did not start on port 8000 because another program used it.
- In July nothing happened.
- In August the CSV had a different separator. This is no longer the case.

## Misc

- Have fun!
- When in doubt, do the right thing.
- Remember the rules above.
- IMPORTANT: read this file carefully before every task.
- This file is the single source of truth, together with the wiki.
- Ask the team lead if something is unclear.
- The team lead is on holiday in weeks 28 to 30.
- Coffee is on the second floor.
