# Spec: secret_audit CLI (Testlauf)

## Ziel
Kleines Python-CLI-Skript (`projects/secret-audit/secret_audit.py`) ohne externe Abhängigkeiten, das einen Zielordner nach potenziellen Secret-Mustern durchsucht.

## Scope & Anforderungen
- Nur Python-Standardbibliothek (`os`, `re`, `sys`, `argparse`, `pathlib`).
- Sucht nach einfachen Mustern wie `PRIVATE KEY`, `ghp_`, `sk-`, `AKIA`, `password\s*=`.
- Ignoriert `.git`, `.venv`, `venv`, `__pycache__`, `node_modules` sowie `.gguf`, `.safetensors`, `.bin`, `.log`.
- Gibt Treffer mit relativem Pfad, Zeilennummer und maskiertem Snippet aus (niemals volle Secrets ausgeben).
- Legt eine kurze `projects/secret-audit/README.md` an.

## Nicht-Ziele
- Keine externen Pakete installieren.
- Keine Dateien automatisch ändern oder löschen.
- Keine Netzwerkzugriffe.

## Abnahme-Check
- `python projects/secret-audit/secret_audit.py C:\AI\projects` läuft ohne Fehler durch.
- Diff und Ausgabe werden vor dem Commit manuell geprüft.
