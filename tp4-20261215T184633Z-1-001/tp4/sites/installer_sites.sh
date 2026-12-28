#!/bin/sh
# Crée les deux sites par nom du TP 4 sur VM2 (à lancer avec sudo)
set -e
mkdir -p /var/www/www.smarttech /var/www/intranet.smarttech
echo '<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><title>Smarttech</title></head><body><h1>Site public de Smarttech Connect</h1></body></html>' > /var/www/www.smarttech/index.html
echo '<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><title>Intranet</title></head><body><h1>Intranet Smarttech : accès réservé au personnel</h1></body></html>' > /var/www/intranet.smarttech/index.html
cp "$(dirname "$0")/smarttech-sites.conf" /etc/apache2/sites-available/
a2ensite smarttech-sites
systemctl reload apache2
echo "Sites installés : www.smarttech.local et intranet.smarttech.local"
