#!/usr/bin/env python3
"""TP 4 - Un serveur HTTP minimal écrit avec des sockets. À lancer sur VM2.
Ouvrir depuis Windows : http://192.168.56.12:8080/"""
import html
import os
import socket
import threading
from urllib.parse import urlsplit, parse_qs

import pymysql

BDD_HOTE = os.environ.get("BDD_HOTE", "192.168.56.11")
BDD = dict(host=BDD_HOTE, user="netinv_app", password="NetInv@2026",
           database="netinventaire", charset="utf8mb4", connect_timeout=5)
PORT = 8080


def interroger(sql, params=()):
    with pymysql.connect(**BDD) as cnx, cnx.cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchall()


def page_html(titre, lignes):
    corps = "".join("<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in l) + "</tr>"
                    for l in lignes)
    return (f"<!DOCTYPE html><html lang='fr'><head><meta charset='UTF-8'><title>{html.escape(titre)}</title></head>"
            f"<body><h2>{html.escape(titre)}</h2><table border='1' cellpadding='5'>"
            f"<tr><th>Nom</th><th>Type</th><th>Adresse IP</th><th>Site</th></tr>{corps}</table>"
            f"<p>Servi par serveur_http.py, sans Apache.</p></body></html>")


def envoyer(conn, code, texte, corps, type_mime="text/html; charset=utf-8"):
    donnees = corps.encode("utf-8")
    entetes = (f"HTTP/1.1 {code} {texte}\r\n"
               f"Content-Type: {type_mime}\r\n"
               f"Content-Length: {len(donnees)}\r\n"     # taille exacte du corps en octets
               "Server: serveur_http.py\r\n"
               "Connection: close\r\n"
               "\r\n")
    conn.sendall(entetes.encode("ascii") + donnees)
    return code


def traiter(conn, adr):
    with conn:
        f = conn.makefile("rb")
        ligne = f.readline().decode("iso-8859-1").strip()     # ligne de requête
        if not ligne:
            return
        entetes = {}
        while True:                                            # en-têtes jusqu'à la ligne vide
            h = f.readline().decode("iso-8859-1").strip()
            if not h:
                break
            nom, _, valeur = h.partition(":")
            entetes[nom.strip().lower()] = valeur.strip()
        try:
            methode, cible, version = ligne.split()
        except ValueError:
            code = envoyer(conn, 400, "Bad Request", "<h1>400 Requête mal formée</h1>")
            print(f"{adr[0]} \"{ligne}\" {code}")
            return
        url = urlsplit(cible)
        try:
            if methode != "GET":
                code = envoyer(conn, 405, "Method Not Allowed", "<h1>405 Méthode non autorisée</h1>")
            elif url.path == "/":
                code = envoyer(conn, 200, "OK", page_html("Tous les équipements",
                               interroger("SELECT nom, type, adresse_ip, site FROM equipements ORDER BY site, nom")))
            elif url.path == "/site":
                site = parse_qs(url.query).get("nom", [""])[0]
                code = envoyer(conn, 200, "OK", page_html(f"Site : {site}",
                               interroger("SELECT nom, type, adresse_ip, site FROM equipements WHERE site = %s", (site,))))
            else:
                code = envoyer(conn, 404, "Not Found", f"<h1>404 : {html.escape(url.path)} introuvable</h1>")
        except pymysql.MySQLError as e:
            print("ERREUR BDD :", e)
            code = envoyer(conn, 503, "Service Unavailable", "<h1>503 Service momentanément indisponible</h1>")
        print(f"{adr[0]} \"{ligne}\" {code} (User-Agent : {entetes.get('user-agent', '?')[:40]})")


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("0.0.0.0", PORT))
    srv.listen()
    print(f"Serveur HTTP minimal en écoute sur le port {PORT} (base : {BDD_HOTE})")
    while True:
        c, a = srv.accept()
        threading.Thread(target=traiter, args=(c, a), daemon=True).start()
