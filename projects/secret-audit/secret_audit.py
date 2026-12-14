import os
import re
import sys
from pathlib import Path

def main():
    # Konfiguration
    ignore_patterns = ["\\.git\\", "\\.venv\\", "\\.env\\", "\\__pycache__\\", "\\node_modules\\"]
    secret_patterns = [
        (r"(PRIVATE KEY|API KEY|SECRET|ACCESS KEY|PASSWORD)", "*****"),
        (r"ghp_[a-zA-Z0-9]{36}", "ghp_*****"),
        (r"sk-[a-zA-Z0-9]{24,}", "sk-*****"),
        (r"AKIA[0-9A-Z]{16}", "AKIA*****"),
        (r"password\s*=[\"'\"]?[\w\-@.]{8,}", "password=*****")
    ]

    if len(sys.argv) < 2:
        print("Usage: python secret_audit.py <directory>")
        sys.exit(1)

    target_dir = Path(sys.argv[1]).resolve()
    script_path = Path(__file__).resolve()

    for root, dirs, files in os.walk(target_dir):
        # Verzeichnisse ignorieren
        dirs[:] = [d for d in dirs if not any(p in d for p in ignore_patterns)]

        for file in files:
            file_path = Path(root) / file

            # Dateitypen ignorieren
            if any(file_path.suffix.lower() in ext for ext in [".gguf", ".safetensors", ".bin", ".log"]):
                continue

            # Selbst-Scanning verhindern
            if file_path == script_path:
                continue

            try:
                with file_path.open(encoding='utf-8', errors='ignore') as f:
                    content = f.read()

                for pattern, mask in secret_patterns:
                    for match in re.finditer(pattern, content):
                        start = max(0, match.start() - 20)
                        end = min(len(content), match.end() + 20)
                        snippet = content[start:end]

                        rel_path = str(file_path.relative_to(target_dir))
                        print(f"[!] Found in {rel_path}:")
                        print(f"   {snippet}")
                        print(f"   Masked: {mask}\n")
            except Exception as e:
                # Fehler beim Lesen der Datei ignorieren
                pass

if __name__ == "__main__":
    main()