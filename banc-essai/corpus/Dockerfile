# Corpus cbom.fr v0.1 : image de test (configurations et certificats du corpus).
FROM debian:13-slim
RUN apt-get update && apt-get install -y --no-install-recommends nginx openssh-server && rm -rf /var/lib/apt/lists/*
COPY config/nginx.conf /etc/nginx/nginx.conf
COPY config/openssl.cnf /etc/ssl/openssl.cnf
COPY config/sshd_config /etc/ssh/sshd_config
COPY certs/serveur-rsa2048.pem certs/serveur-rsa2048.key /etc/nginx/tls/
EXPOSE 443 22
CMD ["nginx", "-g", "daemon off;"]
