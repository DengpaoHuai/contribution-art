"""Construit le dépôt contribution-art : pour chaque case dessinée, N commits vides à midi (UTC) ce jour-là."""
import sys, datetime as dt, pathlib
import dessins, fastimport

ici = pathlib.Path(__file__).parent
commits = []
for annee in dessins.ANNEES:
    for jour, niveau in dessins.jours(annee):
        n = dessins.COMMITS[niveau] * dessins.FACTEUR.get(annee, 1)
        for k in range(n):
            quand = dt.datetime(jour.year, jour.month, jour.day, 12, 0, tzinfo=dt.timezone.utc) + dt.timedelta(seconds=k)
            commits.append((quand, f"pixel {jour.isoformat()} ({k+1}/{n})"))
commits.sort()
fichiers = {n: (ici / n).read_text() for n in ("README.md", "dessins.py", "generer.py", "fastimport.py")}
fastimport.ecrire(sys.stdout.buffer, commits, fichiers, "Add README and the drawing scripts")
