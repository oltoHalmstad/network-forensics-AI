"""Exercise both working directories without changing any source notebook."""
from pathlib import Path
from unittest.mock import patch
from contextlib import chdir
import sys
import nbformat
from nbclient import NotebookClient

root = Path(__file__).resolve().parents[1]
for path in sorted((root / "notebooks").glob("*.ipynb")):
    for cwd in (root, path.parent):
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        if "--kernel" in sys.argv:
            NotebookClient(nb, timeout=120, kernel_name="python3").execute(cwd=str(cwd))
            print("Kernel OK", path.name, cwd.name)
            continue
        for approval in (["", "deny", "APPROVE"] if path.name.startswith("02") else [""]):
            env = {}
            with chdir(cwd), patch("builtins.input", return_value=approval) as ask:
                for cell in nb.cells:
                    if cell.cell_type != "code":
                        continue
                    source = cell.source
                    if approval:
                        source = source.replace("ASK_FOR_APPROVAL = False", "ASK_FOR_APPROVAL = True")
                    exec(compile(source, str(path), "exec"), env)
                if "agent" in env:
                    assert ask.call_count == int(bool(approval))
                    assert bool(env["results"]) == (approval == "APPROVE")
                    assert not env["APPROVED_BY_HUMAN"]
                    if approval == "APPROVE":
                        assert len(env["claims"]) == 2
                else:
                    assert len(env["result"]["predictions"]) == len(env["split"].y_test)
            print("Cells OK", path.name, cwd.name, approval or "default")
