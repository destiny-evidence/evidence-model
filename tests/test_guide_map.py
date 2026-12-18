"""The model map in guide/map/index.html is built from the ontology.

This fails when the ontology or guide/map/template.html has changed and
guide/map/build.py has not been run since."""

import importlib.util
from pathlib import Path

BUILD = Path(__file__).resolve().parents[1] / "guide" / "map" / "build.py"


def test_model_map_is_up_to_date() -> None:
    spec = importlib.util.spec_from_file_location("guide_map_build", BUILD)
    build = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(build)
    assert build.PAGE.read_text() == build.build(), "run python guide/map/build.py"
