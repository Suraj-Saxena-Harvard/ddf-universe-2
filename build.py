"""Builds index.html from src/index.src.html by embedding data/ddf_network.json."""
import json, pathlib
root = pathlib.Path(__file__).parent
data = json.loads((root / "data/ddf_network.json").read_text())
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = (root / "src/index.src.html").read_text().replace("%%DATA%%", blob)
(root / "index.html").write_text(html)
print("index.html built,", len(html), "bytes")
