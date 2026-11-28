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
{% if cookiecutter.include_data_engineering == 'Yes' %}  data_engineering/           source collection, extraction, and transformation code
{% endif %}  features.py                 predictors built from prepared datasets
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

Code belongs in the Python package. Root `data/` contains data files. Large datasets can stay in cloud storage or database tables; their local folders need not contain full copies. Record the actual cloud locations and snapshot or partition identifiers below.

{% if cookiecutter.include_code_scaffold == 'Yes' and cookiecutter.include_data_engineering == 'Yes' %}## Data engineering

Use `dataset.py` to coordinate the dataset workflow. Put independently reusable source adapters and transformations in `{{ cookiecutter.module_name }}/data_engineering/`. Add modules when the project needs them; the folder starts with no source-specific implementation.

| Step | Purpose | Example code, when needed | Evidence or output |
| --- | --- | --- | --- |
| Find sources | Establish whether a source can answer the question | Research and a source record in `references/` | Verified sample, coverage, access terms, availability, cost, and limitations |
| Collect | Retrieve records from an external source | `data_engineering/ingest.py` | Immutable source files and retrieval metadata |
| Stage in cloud storage | Copy identified files to a storage location | Existing `make sync_data_up` / `make sync_data_down`, or a project-specific transfer job | Destination, checksums or counts, and transfer result |
| Extract | Turn documents, pages, or other unstructured inputs into rows | `data_engineering/extract.py` | Structured tables plus source locations and unresolved extraction cases |
| Normalize and combine | Align names, IDs, dates, units, and relationships | `data_engineering/normalize.py` | Consistent tables, duplicate checks, and unmatched-record counts |
| Aggregate | Produce the required level of detail | `data_engineering/aggregate.py` | Checked totals and an explicit definition of what one output row means |

Cloud transfer changes location. Extraction, normalization, and aggregation change content. A storage sync is not proof that the data is valid or ready to analyze. Record and implement these as distinct steps even when one command coordinates them.

Use remote input/output locations directly for cloud jobs. Download a small sample for inspection when useful. Preserve original files and record how each derived table relates to them. For changing sources, retain dated snapshots; retrieval time alone does not establish when information became public.

{% if cookiecutter.dataset_storage.none %}Cloud sync commands are omitted because storage was set to `none`. Add storage configuration and a transfer command only when a provider is selected.
{% else %}The selected storage provider supplies `make sync_data_up` and `make sync_data_down`. These synchronize the `data/` directory; they do not collect external sources or release a validated dataset automatically.
{% endif %}
{% endif %}## Data used by this project

| Dataset | Local path or cloud location | Snapshot / partition | What one row means | Producer / next user |
| --- | --- | --- | --- | --- |
| Source data | Not selected | Not recorded | Not defined | Not implemented |
| Prepared dataset | Not built | Not recorded | Not defined | Not implemented |
| Model-fitting inputs, if applicable | Not built | Not recorded | Not defined | Not implemented |
| Prediction inputs, if applicable | Not built | Not recorded | Not defined | Not implemented |

## Run the project

Run `make` to list the available commands. Record the actual environment, resolved dependency versions, execution locations, and pipeline commands here as they are implemented. A generated code scaffold contains examples, not a working source pipeline or a fitted model.

{% if cookiecutter.docs == 'mkdocs' %}MkDocs was selected. Its site configuration lives in `docs/`; maintain project instructions here and link longer documentation as needed.
{% else %}MkDocs is disabled. This readme, notebooks, and saved reports are sufficient to begin documenting the work.
{% endif %}
## Findings and next decisions

Link each meaningful result to its notebook or report, the exact data used, and the code/settings that produced it. State what changed, why it was tried, what happened, and the next question. Keep uncertain ideas separate from measured findings.

Public articles can later be drafted from these findings and their evidence. Project generation does not create or publish an article.

Based on [Cookiecutter Data Science](https://github.com/drivendataorg/cookiecutter-data-science), with additions from [Ben's fork](https://github.com/benuehlinger/cookiecutter-data-science).
