# Contributing to Blockbench Skills

Use a [bug report](.github/ISSUE_TEMPLATE/bug.yml) for reproducible failures or a [feature request](.github/ISSUE_TEMPLATE/feature.yml) for new behavior. Redact personal paths, tokens and private project data. Share only material you can redistribute.

## Make a change

1. Start a branch from `main`. Keep the change focused on one workflow or defect.
2. Edit the skill under `skills/`. Keep its entry point concise and put detailed procedures in linked references. Use relative links and portable paths. Keep user-specific settings outside the distribution.
3. For a new skill, update the inventory in `scripts/bundle.py`, both skill maps and installation counts. Include attribution and copy the GPL text into any skill that ships executable scripts.
4. Add a regression case in `tests/test_*.py` for changed helper behavior. Validation runs these tests beside the installed `skills/` directory in a temporary project. Use synthetic inputs. Include the relevant versions and separate local results from editor and in-game observations in the pull request.
5. Check the [license terms](LICENSE) and [attribution](NOTICE). Submit changes under the applicable license for each file.

## Run checks locally

Use a fresh virtual environment with Python 3.10+ and Node.js. From the repository root run

```sh
python -m pip install -r requirements.txt "PyYAML>=6.0.2,<7"
python -B tests/validate.py
```

The check uses Git's file list. Stage new files first. It validates metadata, links, license notices, syntax and common private-data patterns. Review your diff for anything sensitive the patterns could miss. The check builds a ZIP in a temporary directory, tests a clean installation and runs the tool checks against that copy.

## Release checklist for maintainers

Update `VERSION` and add a nonempty `## X.Y.Z` section to [CHANGELOG.md](CHANGELOG.md). After reviewing the passing commit, push a matching `vX.Y.Z` tag when ready to publish. A tag push triggers publication automatically.

The release workflow runs the validation suite again, checks the tag against the version and publishes the tested archive with its SHA-256 file. The matching changelog section supplies the release notes. To verify a download on Linux, put both files in the same folder and run `sha256sum --check *.zip.sha256`. Never recycle a published tag.
