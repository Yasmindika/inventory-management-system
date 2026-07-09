import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from unittest.mock import patch
import cli


@patch("builtins.input", side_effect=["7"])
def test_cli_exit(mock_input):
    cli.menu()