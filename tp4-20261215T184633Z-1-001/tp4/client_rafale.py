#!/usr/bin/env python3
"""TP 4 - Envoie trois commandes à la suite, sans attendre. Usage : py client_rafale.py 192.168.56.12"""
import socket
import sys

SERVEUR = sys.argv[1] if len(sys.argv) > 1 else "192.168.56.12"
PORT = 5001

with socket.create_connection((SERVEUR, PORT), timeout=10) as s:
    for commande in ["LISTE", "SITE Dakar", "QUIT"]:
        s.sendall(commande.encode("utf-8"))     # trois appels à sendall()
        print("envoyé :", commande)
