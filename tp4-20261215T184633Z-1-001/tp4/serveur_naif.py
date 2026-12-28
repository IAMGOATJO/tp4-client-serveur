#!/usr/bin/env python3
"""TP 4 - Serveur volontairement naïf : un recv() = un message ? À lancer sur VM2."""
import socket
import time

HOTE, PORT = "0.0.0.0", 5001

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOTE, PORT))
    srv.listen()
    print(f"Serveur naïf en écoute sur {HOTE}:{PORT}")
    while True:
        conn, adr = srv.accept()
        with conn:
            time.sleep(1)                 # le serveur est un peu lent...
            n = 0
            while True:
                donnees = conn.recv(1024)
                if not donnees:
                    break
                n += 1
                print(f"recv() n°{n} : {donnees!r}")
            print(f"--- {n} appel(s) à recv() pour ce client ---")
