# Secret Audit Tool

Ein einfaches CLI-Tool zur Suche nach potenziellen Secret-Mustern in Dateien.

## Verwendung
1. Starte das Skript mit:
   ```bash
   python secret_audit.py <Zielordner>
   ```
2. Das Tool durchsucht rekursiv nach Patterns wie API-Schlüsseln, Passwörtern usw.
3. Es ignoriert standardmäßig Git-Verzeichnisse, virtuelle Umgebungen und andere sensible Ordner.

**Hinweis:** Das Tool maskiert echte Secrets nicht - es identifiziert nur Muster!