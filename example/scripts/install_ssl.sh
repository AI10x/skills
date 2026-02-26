#!/bin/bash

# Script to install Certbot and obtain an SSL certificate
# Usage: sudo ./install_ssl.sh yourdomain.com

DOMAIN=$1

if [ -z "$DOMAIN" ]; then
    echo "Usage: $0 <your-domain.com>"
    exit 1
fi

echo "Updating system packages..."
sudo apt-get update

echo "Installing Certbot..."
sudo apt-get install certbot -y

echo "Obtaining SSL certificate for $DOMAIN..."
# Note: This uses the standalone authenticator. 
# Make sure port 80 is open and not being used by another web server.
sudo certbot certonly --standalone -d $DOMAIN

echo "Certificates obtained. You can find them in /etc/letsencrypt/live/$DOMAIN/"
