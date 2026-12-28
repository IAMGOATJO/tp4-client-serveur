#!/usr/bin/env python3
"""TP 4 - Serveur d'écho TCP itératif (un client à la fois). À lancer sur VM2."""
import socket

HOTE = "0.0.0.0"   # toutes les interfaces (comparer avec bind-address du TP 1)
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOTE, PORT))          # 1. réserver l'adresse et le port
    srv.listen()                    # 2. passer en écoute
    print(f"Serveur d'écho en écoute sur {HOTE}:{PORT}")
    while True:
        conn, adr = srv.accept()    # 3. attendre un client (bloquant)
        print(f"Connexion de {adr[0]}:{adr[1]}")
        with conn:
            while True:
                donnees = conn.recv(1024)      # 4. lire au plus 1024 octets
                if not donnees:                # 0 octet : le client a fermé
                    break
                print(f"  {adr[0]}:{adr[1]} -> {donnees!r}")
                conn.sendall(donnees.upper())  # 5. répondre
        print(f"Déconnexion de {adr[0]}:{adr[1]}")
