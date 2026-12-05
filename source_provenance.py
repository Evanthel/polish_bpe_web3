"""Recognize the documented comments-only translation of the BPE core.

Historical hashes remain historical. A legacy implementation hash is accepted
only when both the exact translated file and its original executable AST match
the source mapping recorded while preparing this English edition.
"""

import ast
import hashlib
import json


def matches_recorded_source(path, recorded_sha256):
    raw = path.read_bytes()
    current = hashlib.sha256(raw).hexdigest()
    if current == recorded_sha256:
        return True
    mapping_path = path.parent / "provenance/source_mapping.json"
    if not mapping_path.is_file():
        return False
    mapping = json.loads(mapping_path.read_text(encoding="utf-8"))
    entry = mapping.get("files", {}).get(path.name, {})
    if entry.get("original_sha256") != recorded_sha256 or entry.get("current_sha256") != current:
        return False
    tree = ast.dump(ast.parse(raw.decode("utf-8")), include_attributes=False)
    return hashlib.sha256(tree.encode()).hexdigest() == entry.get("original_ast_sha256")
