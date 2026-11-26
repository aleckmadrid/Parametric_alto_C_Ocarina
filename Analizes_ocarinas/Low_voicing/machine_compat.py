"""This machine's two differences from the Windows one (H7 round, 2026-11-25), installed from outside as the other hooks are:
no add-on file is changed.

1. Blender 5.2 no longer lets a Geometry Nodes modifier's inputs be set as ID properties: `modifier[identifier] = value` raises
   "id properties not supported for this type". It sets them as `modifier.properties.inputs.<identifier>.value`.
   `ocarina_addon.cavity_nodes.set_modifier_inputs` uses the first form, so on 5.2 every build fails before the cavity is made.
   The replacement tries the add-on's own form first (Blender 5.1) and uses the second only when the first is refused. The
   values set are the same, so a body must come out as before: s3-zA1 against s3-yH7's record is the check.
2. On an exFAT volume macOS keeps a file's extended attributes in a twin named "._<name>". series3_trials.merge() globs
   trials_s3/*.json and fails on the twins; the replacement skips them.
"""
import json

from ocarina_addon import cavity_nodes

_plain_set = cavity_nodes.set_modifier_inputs


def set_modifier_inputs(modifier, values: dict) -> None:
    try:
        return _plain_set(modifier, values)
    except TypeError:                                   # Blender 5.2: inputs are no longer ID properties
        pass
    tree = modifier.node_group
    by_name = {item.name: item for item in tree.interface.items_tree
               if getattr(item, "item_type", "") == "SOCKET" and item.in_out == "INPUT"}
    inputs = modifier.properties.inputs
    for name, value in values.items():
        item = by_name[name]
        getattr(inputs, item.identifier).value = int(value) if item.socket_type == "NodeSocketInt" else float(value)


def install(s3):
    cavity_nodes.set_modifier_inputs = set_modifier_inputs

    def merge() -> dict:
        data = {}
        for f in sorted(s3.lv.TRIAL_DIR.glob("*.json")):
            if f.name.startswith("._"):                 # exFAT's AppleDouble twin, not a record
                continue
            row = json.loads(f.read_text(encoding="utf-8"))
            data[f"{row['preset']}:{row['trial']}"] = row
        s3.MERGED.write_text(json.dumps(data, indent=1), encoding="utf-8")
        return data

    s3.merge = merge
