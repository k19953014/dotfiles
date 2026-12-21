"""在 Herdr App 關閉時套用可攜設定，保留工作區和模組資料。"""
from datetime import datetime
import json
from pathlib import Path

source = Path(__file__).resolve().parent
home = Path.home() / ".config/herdr-app"
backup = home / "backups" / datetime.now().strftime("dotfiles-%Y%m%d-%H%M%S-%f")


def install(relative, content):
    target = home / relative
    if target.exists() and target.read_bytes() == content:
        return
    if target.exists() or target.is_symlink():
        saved = backup / relative
        saved.parent.mkdir(parents=True, exist_ok=True)
        target.rename(saved)
        print("backup", saved)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(content)
    print("updated", target)


def merged(name, keys=None):
    target = home / name
    current = json.loads(target.read_text()) if target.exists() else {}
    incoming = json.loads((source / name).read_text())
    values = incoming if keys is None else {key: incoming[key] for key in keys}
    if current | values == current:
        return target.read_bytes()
    return (json.dumps(current | values, ensure_ascii=False, indent=2) + "\n").encode()


settings = merged("settings.json")
shared = merged("shared.json", ("layout", "workspace.panels"))
for mod in ("better-sidebar", "my-tabs", "scratchpad", "todos"):
    for path in (source / "mods" / mod).rglob("*"):
        if path.is_file() and path.suffix in {".js", ".svg", ".json"}:
            install(path.relative_to(source), path.read_bytes())

for name in ("themes/solarized-light.json", "layouts/main-copy.json", "keys.json"):
    install(name, (source / name).read_bytes())
install("settings.json", settings)
install("shared.json", shared)
