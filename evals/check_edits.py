"""Check a participant's returned Python files. Run on trusted local submissions."""
from pathlib import Path
import runpy
import sys


def check(directory):
    preset = runpy.run_path(str(directory / "export.py"))["preset"]
    for mode, bitrate in (("Compact", 80), ("Standard", 192)):
        for channels in (1, 2, 6):
            assert preset(mode, channels) == {"channels": channels, "kbps": bitrate}
    labels = runpy.run_path(str(directory / "label.py"))
    assert labels["ACTIONS"] == {"en": "Save draft", "de": "Speichern"}
    assert labels["ACTION_ID"] == "submit"


if __name__ == "__main__":
    check(Path(sys.argv[1]))
    print("Preset and label checks passed.")
