#!/usr/bin/env python3
"""TP 4 - Un client HTTP écrit à la main avec une socket.
Usage : py client_http.py <serveur> <chemin> [valeur de l'en-tête Host]
Exemple : py client_http.py 192.168.56.12 / intranet.smarttech.local"""
import socket
import sys

serveur = sys.argv[1] if len(sys.argv) > 1 else "192.168.56.12"
chemin = sys.argv[2] if len(sys.argv) > 2 else "/"
hote = sys.argv[3] if len(sys.argv) > 3 else serveur

requete = (f"GET {chemin} HTTP/1.1\r\n"
           f"Host: {hote}\r\n"
           "User-Agent: client_http.py (TP4 ACSW)\r\n"
           "Connection: close\r\n"
           "\r\n")                                   # ligne vide : fin des en-têtes

with socket.create_connection((serveur, 80), timeout=10) as s:
    s.sendall(requete.encode("ascii"))
    reponse = b""
    while True:                                      # lire jusqu'à la fermeture
        morceau = s.recv(4096)
        if not morceau:
            break
        reponse += morceau

print("===== Requête envoyée =====")
print(requete)
print(f"===== Réponse reçue ({len(reponse)} octets) =====")
print(reponse.decode("utf-8", errors="replace"))
