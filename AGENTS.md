# Workspace Router (ICM Catalog)

Dieser Workspace dient als Agenten-fähiges Lab und Entwicklungs-Hub unter `C:\AI\projects`.
Halte diese Datei kurz: Sie routet zu Kontexten und Regeln, statt Details zu duplizieren.

## Struktur & Zuständigkeiten
- `_factory/references/security-rules.md` — Sicherheitsregeln, Secrets-Schutz, Least Privilege, Human-in-the-Loop.
- `_factory/references/workflow-rules.md` — Arbeitsablauf zwischen Planung, lokalem Agenten-Execution und Git.
- `_factory/_templates/project-starter/` — Basis-Vorlage für neue Mini-Projekte oder Experimente.
- `01_inbox_specs/CONTEXT.md` — Stage 1: Rohideen, Requirements und Architektur-Pläne vor der Umsetzung.
- `02_build_runs/CONTEXT.md` — Stage 2: Aktive Code-Arbeit und Runs in Cline.
- `03_review_checks/CONTEXT.md` — Stage 3: Diff-Prüfung, Tests, Security-Check und Commit-Freigabe.
- `projects/` — Konkrete Mini-Projekte/Labs innerhalb dieses Sammel-Repos.

## Walk Test (Orientierung ohne Gedächtnis)
1. Lies zuerst diese `AGENTS.md` und die `CONTEXT.md` der aktuellen Stage.
2. Lies `_factory/references/security-rules.md`, bevor du Dateien änderst oder Befehle vorschlägst.
3. Ändere Code erst, wenn ein klarer Plan/Scope vorliegt, und halte jeden Schritt an einem klaren Check an.
4. Eigenständige Produkte/Tools mit eigenem Release- oder Dependency-Lifecycle werden in ein eigenes GitHub-Repo ausgegliedert.
