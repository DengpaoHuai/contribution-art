"""Écrit un flux git fast-import : des commits vides datés, puis un dernier commit avec les fichiers."""
import sys, datetime as dt

NOM, MAIL = "Pierrick Hauguel", "pierrickhauguel@outlook.com"

def _data(s):
    b = s.encode(); return b"data %d\n" % len(b) + b + b"\n"

def ecrire(sortie, commits, fichiers, message_final, branche="refs/heads/main"):
    """commits : liste de (datetime aware, message). fichiers : {chemin: contenu}."""
    out = sortie
    marque = 0
    for quand, msg in commits:
        marque += 1
        ts = f"{int(quand.timestamp())} {quand.strftime('%z')}"
        out.write(f"commit {branche}\nmark :{marque}\n".encode())
        out.write(f"author {NOM} <{MAIL}> {ts}\ncommitter {NOM} <{MAIL}> {ts}\n".encode())
        out.write(_data(msg))
        if marque > 1: out.write(f"from :{marque-1}\n".encode())
        out.write(b"\n")
    maint = dt.datetime.now().astimezone()
    ts = f"{int(maint.timestamp())} {maint.strftime('%z')}"
    out.write(f"commit {branche}\nauthor {NOM} <{MAIL}> {ts}\ncommitter {NOM} <{MAIL}> {ts}\n".encode())
    out.write(_data(message_final))
    if marque: out.write(f"from :{marque}\n".encode())
    for chemin, contenu in fichiers.items():
        b = contenu.encode() if isinstance(contenu, str) else contenu
        out.write(f"M 100644 inline {chemin}\n".encode() + b"data %d\n" % len(b) + b + b"\n")
    out.write(b"\ndone\n")
