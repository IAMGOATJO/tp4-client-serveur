#!/usr/bin/env python3
"""TP 4 - Client du protocole INV. Usage : py client_inv.py 192.168.56.12"""
import socket
import sys

SERVEUR = sys.argv[1] if len(sys.argv) > 1 else "192.168.56.12"
PORT = 5002


def lire_reponse(fichier):
    """Lit la ligne d'état, puis exactement le nombre de lignes annoncé."""
    etat = fichier.readline().rstrip("\n")
    code, nombre, message = etat.split(" ", 2)
    lignes = [fichier.readline().rstrip("\n") for _ in range(int(nombre))]
    return int(code), message, lignes


with socket.create_connection((SERVEUR, PORT), timeout=10) as s:
    f = s.makefile("r", encoding="utf-8", newline="\n")   # lecture ligne par ligne
    print(lire_reponse(f))                                 # message d'accueil 220
    while True:
        commande = input("INV> ").strip()
        if not commande:
            continue
        s.sendall((commande + "\n").encode("utf-8"))      # le \n délimite le message
        code, message, lignes = lire_reponse(f)
        print(f"[{code}] {message}")
        for ligne in lignes:
            print("   ", " | ".join(ligne.split(";")))
        if code == 221:
            break
