# Python Workflow

| Aufgabe             | Python früher          | Mit uv               | Node                                   |
| ------------------- | ---------------------- | -------------------- | -------------------------------------- |
| Virtuelle Umgebung  | `python -m venv .venv` | `uv venv`            | automatisch durch node_modules         |
| Pakete installieren | `pip install ...`      | `uv pip install ...` | `npm install` / `pnpm add`             |
| Lockfile            | kompliziert            | `uv pip compile`     | `package-lock.json` / `pnpm-lock.yaml` |
| Binaries ausführen  | `python script.py`     | gleich               | `npx`                                  |



## Wie arbeiten Profis mit Python?

Eigentlich immer so:

Projektordner öffnen

uv venv (einmalig)

.venv aktivieren

uv pip install ...

python script.py


## Aktivieren/Deaktivieren
### Aktivieren:
```
source .venv/bin/activate
```

### Deaktivieren:
```
deactivate
```

→ Danach nutzt dein Terminal wieder das normale, systemweite Python.