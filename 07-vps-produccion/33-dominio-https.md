# Caso 33 — Dominio y HTTPS

Tu servidor con nombre real y candado verde.

## Tareas

- [ ] Apuntar un dominio (o DNS gratis tipo DuckDNS) a la IP del VPS
- [ ] Instalar nginx como reverse proxy hacia tus apps
- [ ] Instalar certbot y emitir certificado Let's Encrypt
- [ ] Forzar redirección HTTP → HTTPS

## Verificación

```bash
curl -I https://tudominio.duckdns.org   # 200 OK sobre TLS
sudo certbot certificates               # certificado vigente
```
