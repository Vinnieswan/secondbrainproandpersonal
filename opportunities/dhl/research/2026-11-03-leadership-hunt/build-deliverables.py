"""Offline export entry point for the active Nooks-only workflow."""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parent / "nooks-only" / "build-exports.py"), run_name="__main__")
