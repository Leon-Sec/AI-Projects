# Security & Agent Safety Rules

## Grundsätze
1. **Kein Secret-Leakage:** `.env`, Keys, Zertifikate und Zugangsdaten gehören niemals ins Repo oder in Agent-Kontexte.
2. **Kein blinder Auto-Write/Auto-Exec:** Schreibzugriffe und Shell-Befehle bleiben durch den Menschen freigegeben, solange ein Task nicht explizit und eng begrenzt freigegeben wurde.
3. **Kleinstmögliche Berechtigungen:** Skripte und Tools nur mit den Rechten und Pfaden ausstatten, die für den Zweck zwingend nötig sind.
4. **Reproduzierbarkeit & Nachvollziehbarkeit:** Änderungen klein halten, verständlich committen und `git status` / `git diff` vor dem Push prüfen.
