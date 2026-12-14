# Threat Model: Lokale Coding- & Security-Agenten

## 1. Kontext & Systemgrenze
- **Infrastruktur:** Lokale Inferenz auf dedizierter GPU (`AMD Radeon RX 7900 XT`, 20 GB VRAM) via `llama-server` (`Qwen3-14B-Q5_K_M.gguf`), ohne zwingenden Abfluss von Projekt- oder Sensitivdaten in externe Cloud-APIs.
- **Arbeitsbereich:** Lokaler Workspace (`C:\AI\projects`) mit strukturierter ICM-Trennung (`01_inbox_specs/`, `02_build_runs/`, `03_review_checks/`, `projects/`).
- **Agent & Leitplanken:** `Cline` als ausführender Agent, gesteuert über `AGENTS.md`, `.clinerules`, `.clineignore`, `02_build_runs/CONTEXT.md` und manuelle Freigabe (Human-in-the-Loop).

## 2. Bedrohungen & Gegenmaßnahmen (Controls)

| ID | Angriffsvektor / Szenario | Potenzieller Schaden | Technische & prozessuale Controls |
| :--- | :--- | :--- | :--- |
| **T-01** | **Unkontrollierte Tool- & Command-Execution** | Unbeabsichtigte Dateiänderungen, Systemeingriffe oder unerwünschte Befehle | Human-in-the-Loop bei Schreib-/Befehlsfreigabe; klare Scope-Vorgaben in `CONTEXT.md` und `.clinerules` |
| **T-02** | **Data Leakage & Context-Exfiltration** | Abfluss von Secrets, Credentials oder vertraulichen Dokumenten in Kontext oder Logs | Ausschluss sensibler Pfade via `.clineignore` / `.gitignore`; lokale Inferenz; Secret-Prüfungen und Maskierung |
| **T-03** | **Prompt Injection & Scope-Drift** | Manipulierte Inhalte oder unklare Prompts lenken den Agenten aus dem Zielbereich | Trennung von Lese-Kontext und Umsetzung; strikte Vorgabe der erlaubten Zieldateien pro Run |
| **T-04** | **Beschleunigte Angriffsketten (z. B. ARTEX / lokale LLMs)** | Automatisierte Aufklärung, Credential-/Access-Versuche und Lateral Movement laufen schneller als klassische Review-Zyklen | Reduktion der Angriffsfläche, priorisiertes Patch-/Exposure-Management, Detection & Alerting sowie kurze Reaktionszeiten |
| **T-05** | **Shadow Local AI auf Endgeräten** | Unverwaltete lokale Runtimes/Modelle, veraltete Stände, fehlende Nachvollziehbarkeit | Inventarisierung/Sichtbarkeit im Netz und auf Clients, klare Leitlinien für lokalen KI-Betrieb |

## 3. Priorisierung (Top-3-Fokus für den IT-Security-Alltag)
1. **Unkontrollierte Ausführung & Scope-Drift (T-01 / T-03):** Sobald ein Agent Werkzeuge und Shell nutzen kann, ist fehlende Begrenzung das direkte Risiko für Integrität und Betrieb.
2. **Data Leakage über Kontext & Artifacts (T-02):** Unbeabsichtigtes Einlesen sensibler Dateien oder ungeschützte Secret-Ausgaben in Logs/Outputs.
3. **Geschwindigkeitsvorsprung automatisierter Angriffe (T-04):** Wenn Angreifer Ketten automatisieren, gewinnt die Verteidigung durch saubere Basics (Härtung, Berechtigungen, Detection, schnelle Remediation) statt dicker Richtlinien.

## 4. Audit-Nachweise (Evidence)
- Regelbasis & Vorgaben: `AGENTS.md`, `.clinerules`, `.clineignore`, `_factory/references/security-rules.md`
- Run-Steuerung & Nachvollziehbarkeit: `01_inbox_specs/`, `02_build_runs/CONTEXT.md`, `03_review_checks/`
- Versionshistorie & Freigaben: Git-Commits, Diff-Reviews und reproduzierbare CLI-Testläufe