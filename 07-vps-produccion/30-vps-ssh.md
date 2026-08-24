# Caso 30 — VPS Real: SSH y Seguridad

Creas tu servidor, entras por SSH con llaves y lo blindas.

## Tareas

- [ ] Crear VPS free tier (EC2 u Oracle Free) con Ubuntu LTS
- [ ] Conectar por SSH con su llave
- [ ] Crear usuario propio (no root) con sudo
- [ ] `apt update && apt upgrade`
- [ ] Configurar ufw: permitir OpenSSH, activar firewall
- [ ] Deshabilitar login por password (solo llaves)

## Verificación

```bash
ssh tu-usuario@TU-IP        # entra sin password
sudo ufw status             # active + OpenSSH
```
