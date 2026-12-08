"""Data model package for DCAT_AP_Plus_Material_Science_Engineering."""

from pathlib import Path
from .dp_mse import *  # noqa: F403

THIS_PATH = Path(__file__).parent

SCHEMA_DIRECTORY = THIS_PATH.parent / "schema"
MAIN_SCHEMA_PATH = SCHEMA_DIRECTORY / "dp_mse.yaml"
