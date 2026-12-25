# Notes for agents working on LabConstrictor-napari

The README says what the plugin is; [docs/REFERENCE.md](docs/REFERENCE.md) has the technical rules, the tests, linting and releasing.

## Documentation

Each topic of the LabConstrictor ecosystem has exactly one owner page, and every other page links to it instead of copying it. The owner table is "Sources of truth" in [LabConstrictor-Site's AGENTS.md](https://github.com/CellMigrationLab/LabConstrictor-Site/blob/main/AGENTS.md#sources-of-truth).

- This repository owns the **napari guide**, [docs/user-guide.md](docs/user-guide.md): how to install the plugin, open it, check that it worked, and what to do when something does not work. The Site publishes it at <https://cellmigrationlab.github.io/LabConstrictor-Site/guides/napari/>.
- It is the only page with the user install command and the current version numbers (of the plugin and of LabConstrictor-Tools). Update them there after a release; every other page, here or in other repositories, links to the guide.
- The Site fetches the guide, so its links and pictures must be absolute addresses, and its first heading is the menu title.
- Write in the Site's style ([DESIGN.md](https://github.com/CellMigrationLab/LabConstrictor-Site/blob/main/DESIGN.md)): sentence case, plain words, link text that says where it goes.
- A developer procedure (running the tests, releasing) may keep the commands it needs, but not the user install command.

## Before you say it is done

- `black --check .`, `ruff check .`, `python scripts/check_annotations.py` and `mypy`.
- The scripts `tests/test_*.py`, each on its own: see [Tests](docs/REFERENCE.md#tests).
- Do not loosen a check or a test to make it pass. Say what you ran, and what you could not.

## Independent review

Before a change to code, checks, Actions, schemas, licences or what becomes public is merged, an agent
that did not write it reviews it. Start one without this conversation, or ask the owner to. Give it the
number of the pull request, and say what is unfinished on purpose. A corrected typo or an ordinary new
record does not need this.

If you are the reviewer:

- Follow this section as it is on `main`. Change nothing on GitHub; work in your own new copy.
- Read the change before you run it. If it comes from a stranger, run it only where there are no
  passwords or private files. Use invented data, and keep private details out of the report.
- Check that each claim in the description is true, and that the pull request points at `main`.
- Run the checks and builds on `main` and on the change, without steps that publish or write issues.
  Compare the results: the description must explain every difference.
- Try to break it: files that passed before, things people really do, mistakes, and tests that cannot fail.
- Look for private information that becomes public, permissions that are too wide, owners or licences
  that nothing confirms, and other places that need the same change.
- Report first in two plain sentences: is it safe, and what must the owner decide? Then the verdict
  (merge, merge after corrections, or do not merge) and the commit, and the problems, the most serious
  first: where, how you showed it, what happens because of it, and the smallest correction. Say what you
  only suspect and what you could not check. No remarks about style.

If you wrote the change, check each finding before you correct it; a reviewer can be wrong. Tell the owner
which ones you did not follow and why. Do not merge unless the owner asked you to.
