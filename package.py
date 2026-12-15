"""Build only the public skill and the empty starter workspace."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
SKILL = {f"chisme/{name}": ROOT / "skill" / name
         for name in ("SKILL.md", "registry.json", "agents/openai.yaml")}


def pack(filename, entries):
    path = ROOT / "downloads" / filename
    path.parent.mkdir(exist_ok=True)
    with ZipFile(path, "w") as archive:
        for name, source in entries.items():
            info = ZipInfo(name)
            info.external_attr = (0o40755 if source is None else 0o100644) << 16
            if source is None:
                info.external_attr |= 0x10
            archive.writestr(info, source.read_bytes() if source else b"", compress_type=ZIP_DEFLATED)
    with ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise ValueError("Corrupt archive")
    print(filename, path.stat().st_size, "bytes")


if __name__ == "__main__":
    settings = ROOT / "setup/tasks.json"
    if any(p["status"] != "registered" for p in json.loads(settings.read_text()).values()):
        raise ValueError("Starter settings must leave every provider off")
    pack("chisme.zip", SKILL)
    pack("chisme-starter.zip", {
        "START-HERE.md": ROOT / "setup/START-HERE.md",
        **SKILL,
        "flows/tasks.json": settings,
        "flows/collaborators/": None,
    })
