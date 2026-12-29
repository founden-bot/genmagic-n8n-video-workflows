#!/usr/bin/env python3
import glob, json, sys

files = sorted(glob.glob("workflows/*.json"))
assert files, "No workflow JSON files found"
for f in files:
    wf = json.load(open(f))
    assert "nodes" in wf and "connections" in wf, f"Invalid schema in {f}"
    assert len(wf["nodes"]) >= 10, f"Expected production multi-node workflow in {f}, got {len(wf['nodes'])}"
    gm_nodes = [
        n for n in wf["nodes"]
        if n.get("type") == "n8n-nodes-genmagic.genMagic"
        or n.get("parameters", {}).get("nodeCredentialType") == "genMagicApi"
    ]
    assert len(gm_nodes) >= 2, f"Expected a step that starts the work and one that reads it back in {f}"
    print(f"OK: {f} ({len(wf['nodes'])} nodes, {len(gm_nodes)} GenMagic nodes)")
print("All n8n workflows validated successfully.")
