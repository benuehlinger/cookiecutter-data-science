import ast
import subprocess
import sys
from itertools import product

import pytest
import tomlkit
from conftest import bake_project, default_args
from test_creation import verify_files, verify_folders


@pytest.mark.parametrize(
    "scaffold,docs",
    list(product(["Yes", "No"], ["none", "mkdocs"])),
)
def test_project_layout(scaffold, docs):
    settings = {
        **default_args,
        "include_code_scaffold": scaffold,
        "docs": docs,
        "environment_manager": "none",
        "dependency_file": "requirements.txt",
        "linting_and_formatting": "ruff",
        "open_source_license": "MIT",
        "dataset_storage": {"none": "none"},
    }
    with bake_project(settings) as root:
        verify_folders(root, settings)
        verify_files(root, settings)
        package = root / settings["module_name"]
        assert all(part.name == part.name.lower() for part in root.rglob("*"))
        metadata = tomlkit.parse((root / "pyproject.toml").read_text())["project"]
        assert (root / metadata["readme"]).is_file()
        assert (root / metadata["license"]["file"]).is_file()
        for source in package.rglob("*.py"):
            ast.parse(source.read_text())
        help_result = subprocess.run(
            ["make", "help", f"PYTHON_INTERPRETER={sys.executable}"],
            cwd=root,
            capture_output=True,
            text=True,
        )
        assert help_result.returncode == 0, help_result.stderr
        assert "Available rules:" in help_result.stdout


@pytest.mark.parametrize(
    "storage,remote",
    [
        ({"none": "none"}, None),
        ({"s3": {"bucket": "bucket-name", "aws_profile": "default"}}, "s3://"),
        ({"gcs": {"bucket": "bucket-name"}}, "gs://"),
        ({"azure": {"container": "container-name"}}, "az storage blob"),
    ],
)
def test_storage_recipes_are_distinct_from_data_transforms(storage, remote):
    settings = {
        **default_args,
        "include_code_scaffold": "Yes",
        "docs": "none",
        "environment_manager": "none",
        "dependency_file": "requirements.txt",
        "linting_and_formatting": "ruff",
        "dataset_storage": storage,
    }
    with bake_project(settings) as root:
        result = subprocess.run(
            ["make", "-n", "sync_data_up", "sync_data_down"],
            cwd=root,
            capture_output=True,
            text=True,
        )
        if remote is None:
            assert result.returncode != 0
            assert "No rule to make target" in result.stderr
        else:
            assert result.returncode == 0, result.stderr
            assert remote in result.stdout
            assert "dataset.py" not in result.stdout
        assert (root / "data/raw/.gitkeep").read_text() == ""
