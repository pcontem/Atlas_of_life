"""Where a volume hangs from the tree: `attach_to` of its _volume.yaml (owner's request of 2027-01-01, CLAUDE.md §4.2).

One node for the whole volume (`attach_to: amniota`), or, for a volume whose groups belong to different branches, a map:
    attach_to:
      default: metazoa                # root clades not named below
      radiodonta: arthropoda_sl       # this root clade hangs from that node
      genera: [bilateria, spiralia]   # other nodes in which genera of the volume (or excluded names) may sit directly
"""


def node_of(v, root):
    a = v["attach_to"]
    return a if isinstance(a, str) else a.get(root, a["default"])


def nodes(v):
    """Every node of the tree the volume touches."""
    a = v["attach_to"]
    return [a] if isinstance(a, str) else sorted({x for k, x in a.items() if k != "genera"} | set(a.get("genera") or []))
