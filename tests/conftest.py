"""
Pytest configuration and shared fixtures
"""
import os
import shutil
import pytest


@pytest.fixture
def setup_templates(tmp_path, monkeypatch):
    """
    Setup templates directory in tmp_path and change to that directory
    """
    monkeypatch.chdir(tmp_path)
    templates_src = os.path.join(os.path.dirname(__file__), "fixtures", "templates")
    if os.path.exists(templates_src):
        shutil.copytree(templates_src, "templates")
    return tmp_path
