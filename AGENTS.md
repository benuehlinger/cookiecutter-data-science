# Working on this template

- This repository generates projects. Keep template maintenance separate from the generated project's research and data.
- Preserve Cookiecutter's top-level structure: data files in `data/`, source code in the generated Python package, and standard `notebooks/`, `references/`, `models/`, and `reports/` folders.
- Use lowercase generated filenames. Preserve case when a tool requires it, including `AGENTS.md` and `SKILL.md`. Do not introduce numbered top-level workflow folders.
- Start project-specific data preparation in `dataset.py`; add modules as actual work requires them. Keep manageable projects self-contained. Use Ben's separate `bens-data-lake` repository for large datasets requiring cloud hosting or datasets shared across projects. Document the producing repository, dataset location, and snapshot in the project readme.
- Distinguish source collection, cloud transfer, extraction, normalization, and aggregation. Storage location and dataset transformation are separate concerns. Cloud settings and jobs do not require full local data copies.
- Default documentation to `none`; retain MkDocs as an option. Keep one human project readme with the question, current state, dataset locations, run commands, evidence, and next step.
- New skills are still under discussion. Do not recreate a broad model-development skill or add a skill catalog without a concrete requested action.
- Keep the fork close to upstream. Explain local changes in the root readme and preserve attribution and licensing.
- Options live in `ccds.json`; generation cleanup is in `hooks/post_gen_project.py`. A scaffold-disabled project must still contain only the package's `__init__.py`.
- Generation tests assert exact output inventories. Update those inventories for template additions and exercise optional branches explicitly. Run `python -m pytest tests -FF` in the development environment for the generation matrix without creating every supported environment manager's environment.
- Verify generated projects and package metadata in fresh temporary output directories. Report what was run and any unverified cloud behavior. Do not run live cloud transfers or use real credentials merely to test the template.
