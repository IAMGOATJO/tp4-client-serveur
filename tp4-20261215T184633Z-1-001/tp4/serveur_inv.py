#!/usr/bin/env python3
"""TP 4 - Serveur du protocole INV (NetInventaire sur TCP). À lancer sur VM2.

Protocole (texte UTF-8, une commande par ligne terminée par \\n) :
  LISTE            tous les équipements
  SITE <nom>       les équipements d'un site
  COMPTE           nombre d'équipements par site
  QUIT             fin de la session
Réponse : une ligne d'état « <code> <nombre de lignes> <message> »,
suivie d'exactement <nombre de lignes> lignes de données (champs séparés par « ; »).
"""
import os
import socketserver

import pymysql

BDD_HOTE = os.environ.get("BDD_HOTE", "192.168.56.11")   # VM1
BDD = dict(host=BDD_HOTE, user="netinv_app", password="NetInv@2026",
           database="netinventaire", charset="utf8mb4", connect_timeout=5)
PORT = 5002


def interroger(sql, params=()):
    """Exécute une requête préparée et retourne les lignes."""
    with pymysql.connect(**BDD) as cnx, cnx.cursor() as cur:
        cur.execute(sql, params)          # %s : valeurs passées séparément
        return cur.fetchall()


class GestionnaireINV(socketserver.StreamRequestHandler):
    """Un objet par client ; ThreadingTCPServer le fait tourner dans son propre thread."""

    def repondre(self, code, message, lignes=()):
        self.wfile.write(f"{code} {len(lignes)} {message}\n".encode("utf-8"))
        for ligne in lignes:
            self.wfile.write((";".join(str(c) for c in ligne) + "\n").encode("utf-8"))

    def handle(self):
        adr = f"{self.client_address[0]}:{self.client_address[1]}"
        print(f"Connexion de {adr}")
        self.repondre(220, "NetInventaire INV/1.0 pret")
        for brute in self.rfile:                  # lit ligne par ligne jusqu'au \n
            ligne = brute.decode("utf-8", errors="replace").strip()
            print(f"  {adr} -> {ligne!r}")
            commande, _, argument = ligne.partition(" ")
            commande = commande.upper()
            try:
                if commande == "LISTE":
                    lignes = interroger("SELECT nom, type, adresse_ip, site FROM equipements ORDER BY site, nom")
                    self.repondre(200, "OK", lignes)
                elif commande == "SITE" and argument:
                    lignes = interroger("SELECT nom, type, adresse_ip, site FROM equipements WHERE site = %s ORDER BY nom",
                                        (argument,))
                    if lignes:
                        self.repondre(200, "OK", lignes)
                    else:
                        self.repondre(404, f"Aucun equipement sur le site {argument}")
                elif commande == "COMPTE":
                    lignes = interroger("SELECT site, COUNT(*) FROM equipements GROUP BY site ORDER BY site")
                    self.repondre(200, "OK", lignes)
                elif commande == "QUIT":
                    self.repondre(221, "Au revoir")
                    break
                else:
                    self.repondre(400, "Commande inconnue")
            except pymysql.MySQLError as e:
                print(f"  ERREUR BDD : {e}")              # détail : côté serveur seulement
                self.repondre(503, "Base de donnees indisponible")
        print(f"Déconnexion de {adr}")


socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), GestionnaireINV) as serveur:
    print(f"Serveur INV en écoute sur le port {PORT} (base : {BDD_HOTE})")
    serveur.serve_forever()
