"""Convert data/pools.yaml to data/pools.json for the static site (requires PyYAML)."""
import json, pathlib, yaml
root = pathlib.Path(__file__).resolve().parent.parent
data = yaml.safe_load((root / "data/pools.yaml").read_text())
(root / "data/pools.json").write_text(json.dumps(data, indent=2, default=str) + "\n")
print(f"wrote data/pools.json ({len(data.get('pools', []))} pools)")
