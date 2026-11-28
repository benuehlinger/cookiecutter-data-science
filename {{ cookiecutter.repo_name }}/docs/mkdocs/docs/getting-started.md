# Getting started

See `readme.md` in the project root for the project setup and dataset instructions.
Run `make help` from the project root with the project's Python environment active.
{% if not cookiecutter.dataset_storage.none %}
Once you have access to the configured cloud storage, run `make sync_data_down` to copy files into `data/`.
{% endif %}
