#!/usr/bin/env bash
# Sets up web servers for the deployment of web_static.

apt-get update -y
apt-get install -y nginx

mkdir -p /data/web_static/releases/test/
mkdir -p /data/web_static/shared/

cat << 'HTML' > /data/web_static/releases/test/index.html
<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>
HTML

ln -sfn /data/web_static/releases/test/ /data/web_static/current
chown -R ubuntu:ubuntu /data/

cat << 'NGINX' > /etc/nginx/sites-available/default
server {
    listen 80 default_server;
    listen [::]:80 default_server;
    add_header X-Served-By $hostname;
    root /var/www/html;
    index index.html index.htm index.nginx-debian.html;

    location /hbnb_static/ {
        alias /data/web_static/current/;
    }

    location /redirect_me {
        return 301 https://youtube.com;
    }

    error_page 404 /404.html;
    location = /404.html {
        internal;
    }
}
NGINX

service nginx restart
exit 0
