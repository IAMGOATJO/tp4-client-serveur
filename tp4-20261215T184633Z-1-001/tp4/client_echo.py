#!/usr/bin/env python3
"""TP 4 - Client d'écho TCP. Usage : py client_echo.py 192.168.56.12"""
import socket
import sys

SERVEUR = sys.argv[1] if len(sys.argv) > 1 else "192.168.56.12"
PORT = 5000

with socket.create_connection((SERVEUR, PORT), timeout=10) as s:
    ip, port = s.getsockname()
    print(f"Connecté à {SERVEUR}:{PORT} depuis {ip}:{port}  (ligne vide pour quitter)")
    while True:
        ligne = input("> ")
        if not ligne:
            break
        s.sendall(ligne.encode("utf-8"))
        reponse = s.recv(1024)
        print("<", reponse.decode("utf-8"))
