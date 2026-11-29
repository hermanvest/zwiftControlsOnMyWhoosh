import re

import pytest

from zwiftcontrols.macos import _MYWHOOSH_PROCESS_PATTERN


@pytest.mark.parametrize("name", ["MyWhoosh", "MyWhoosh Indoor Cycling App"])
@pytest.mark.parametrize("directory", ["MacOS", "UE"])
def test_mywhoosh_process_pattern(name, directory):
    path = f"/Applications/{name}.app/Contents/{directory}/{name}"
    assert re.search(_MYWHOOSH_PROCESS_PATTERN, path)


@pytest.mark.parametrize("path", [
    "/Applications/OtherMyWhoosh.app/Contents/MacOS/game",
    "/Applications/Other.app/Contents/MacOS/MyWhoosh",
    "/Applications/MyWhoosh.app/Contents/Helpers/helper",
])
def test_mywhoosh_process_pattern_rejects_unrelated_paths(path):
    assert not re.search(_MYWHOOSH_PROCESS_PATTERN, path)
