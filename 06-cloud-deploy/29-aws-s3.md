# Caso 29 — AWS S3

Nube real: bucket sirviendo tu sitio estático.

## Tareas

- [ ] Crear cuenta AWS Free Tier + usuario IAM con acceso programático
- [ ] Instalar y configurar `aws configure` (access key, región)
- [ ] Crear bucket S3
- [ ] Subir `web/` con `aws s3 cp --recursive`
- [ ] Habilitar Static Website Hosting + política pública de lectura

## Verificación

```bash
aws s3 ls s3://mi-bucket/
curl -I http://mi-bucket.s3-website-region.amazonaws.com
```
