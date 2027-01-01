"""Simple function plugin registration and packaged resources."""

from pathlib import Path


PLUGIN_NAME = "simple"
PLUGIN_GITHUB = "https://github.com/marsipu/mne-nodes_simple"
CONFIG_PATH = Path(__file__).parent / "simple_functions_config.json"
SCRIPT_PATH = Path(__file__).parent / "simple_functions.py"