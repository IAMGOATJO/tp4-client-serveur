#!/usr/bin/env python3
"""TP 4 - Serveur d'écho concurrent : un thread par client. À lancer sur VM2."""
import socket
import threading

HOTE, PORT = "0.0.0.0", 5000


def servir(conn, adr):
    nom = threading.current_thread().name
    print(f"[{nom}] connexion de {adr[0]}:{adr[1]}")
    with conn:
        while True:
            donnees = conn.recv(1024)
            if not donnees:
                break
            print(f"[{nom}] {adr[0]}:{adr[1]} -> {donnees!r}")
            conn.sendall(donnees.upper())
    print(f"[{nom}] déconnexion de {adr[0]}:{adr[1]}")


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOTE, PORT))
    srv.listen()
    print(f"Serveur d'écho concurrent en écoute sur {HOTE}:{PORT}")
    while True:
        conn, adr = srv.accept()
        threading.Thread(target=servir, args=(conn, adr), daemon=True).start()
        print(f"Threads actifs : {threading.active_count() - 1}")
