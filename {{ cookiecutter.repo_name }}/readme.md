# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Current question and progress

- **Question:** What decision or research question does this project address?
- **Current state:** Project created; no data pipeline or model has been implemented yet.
- **Latest finding:** None yet. Link the evidence when available.
- **Next step:** Identify the minimum useful dataset and inspect a small source sample.

## Project organization

```text
data/                         actual datasets, or small local samples of cloud datasets
  external/                   data supplied by third parties
  raw/                        original source files, preserved unchanged
  interim/                    extracted, cleaned, or combined intermediate tables
  processed/                  checked tables ready for analysis or modeling
{{ cookiecutter.module_name }}/                         Python source code
{% if cookiecutter.include_code_scaffold == 'Yes' %}  config.py                   paths and project configuration
  dataset.py                  entry point for building datasets
  features.py                 predictors built from prepared datasets
  modeling/                   model fitting and prediction code
  plots.py                    figures and visual summaries
{% endif %}notebooks/                    exploration and explanation; number notebooks in reading order
references/                   outside sources, data dictionaries, and source records
models/                       fitted models and their metadata
reports/                      readable results and supporting experiment evidence
  figures/                    exported figures
docs/                         longer documentation when needed
makefile                      commands and their dependencies
pyproject.toml                package and tool configuration
readme.md                     this project's question, state, and run instructions
```

Code belongs in the Python package. Root `data/` contains data files. Keep manageable projects self-contained, starting data preparation in `dataset.py` when the code scaffold is enabled. Add modules when the work needs them.

Use Ben's separate `bens-data-lake` repository for large datasets requiring cloud hosting or datasets shared across projects. The research project reads those datasets and keeps its own analysis, model inputs, and results. Record the producing repository, actual dataset location, and snapshot below; full local copies are optional.

Preserve source files unchanged and record how derived tables were produced. For changing sources, retain dated snapshots; retrieval time alone does not establish when information became public.

## Data used by this project

| Dataset | Local path or cloud location | Snapshot / partition | What one row means | Producing repository / code |
| --- | --- | --- | --- | --- |
| Source data | Not selected | Not recorded | Not defined | Not implemented |
| Prepared dataset | Not built | Not recorded | Not defined | Not implemented |
| Model-fitting inputs, if applicable | Not built | Not recorded | Not defined | Not implemented |
| Prediction inputs, if applicable | Not built | Not recorded | Not defined | Not implemented |

## Run the project

Run `make help` from the project root with the project's Python environment active. Record the environment, dependency versions, and commands for each pipeline step here as you add them.

{% if cookiecutter.docs == 'mkdocs' %}MkDocs was selected. Its site configuration lives in `docs/`; maintain project instructions here and link longer documentation as needed.
{% else %}MkDocs is disabled. This readme, notebooks, and saved reports are sufficient to begin documenting the work.
{% endif %}
## Findings and next decisions

Link each meaningful result to its notebook or report, the exact data used, and the code/settings that produced it. State what changed, why it was tried, what happened, and the next question. Keep uncertain ideas separate from measured findings.

Public articles can later be drafted from these findings and their evidence. Project generation does not create or publish an article.

Based on [Cookiecutter Data Science](https://github.com/drivendataorg/cookiecutter-data-science), with additions from [Ben's fork](https://github.com/benuehlinger/cookiecutter-data-science).
