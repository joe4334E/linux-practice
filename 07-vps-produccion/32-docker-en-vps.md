# Caso 32 — Docker en Tu VPS

El proyecto completo contenedorizado en producción.

## Tareas

- [ ] Instalar Docker Engine + plugin compose (repositorio oficial)
- [ ] Clonar `proyecto-guiado` en el VPS
- [ ] `docker compose up -d` con app + base de datos
- [ ] Revisar volúmenes y puertos expuestos

## Verificación

```bash
docker ps                 # contenedores corriendo
docker compose ps         # servicios healthy
curl localhost:PUERTO     # app respondiendo
```
