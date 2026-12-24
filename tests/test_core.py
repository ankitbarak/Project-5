from data_dictionary.core import project_info, save_json
import json


def test_project_metadata_is_specific():
    info = project_info()
    assert info["name"] == "Data Dictionary"
    assert info["features"]


def test_json_export_creates_parent_directory(tmp_path):
    target = tmp_path / "out" / "result.json"
    save_json(target, {"ok": True})
    assert json.loads(target.read_text()) == {"ok": True}
