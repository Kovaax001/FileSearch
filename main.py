from pathlib import Path
import search_algo
LIMITE_MO = 5 * 1024 * 1024
extensions = [".txt",".json",".readme",".md",".rst",".log",".text",".nfo",".csv",".tsv",".xml",".yaml",".yml",".toml",".sql"]
chemins = []
OUTPUT = Path("output.txt").resolve()
my_dir = Path.home()
DOSSIERS_EXCLUS = {"AppData"}

for dossier, sous_dossiers, fichiers in my_dir.walk():
    sous_dossiers[:] = [d for d in sous_dossiers if d not in DOSSIERS_EXCLUS]
    for nom in fichiers:
        p = dossier / nom
        if p.suffix.lower() in extensions and p.resolve() != OUTPUT:
            try:
                if p.stat().st_size < LIMITE_MO:
                    chemins.append(p)
            except OSError:
                print(f"FileNotFound ou PermissionError {p}")   

with open(OUTPUT, "w", encoding="utf-8") as file:
    for i in range(len(chemins)):
        try:
            with chemins[i].open(encoding="utf-8", errors="ignore") as f:
                arg = search_algo.deep_search(f.read())   
                file.write(arg)
        except OSError:
            print(f"Erreur de perm {chemins[i]}")
