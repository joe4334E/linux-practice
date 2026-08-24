# Caso 23 — LAMP en Local

Apache + PHP + MariaDB en tu propia máquina: el stack completo corriendo en localhost.

## Tareas

- [ ] Instalar: `apache2`, `php`, `php-mysql`
- [ ] Servir también el sitio estático `web/` del proyecto-guiado desde Apache
- [ ] Desplegar `api-php/` en `/var/www/html`
- [ ] Configurar conexión de la app a tu BD `tienda` (usuario del caso 22)
- [ ] Abrir localhost en el navegador y probar el CRUD contra la BD
- [ ] Revisar logs de Apache si algo falla (`/var/log/apache2/error.log`)

## Verificación

```bash
systemctl is-active apache2
curl localhost/api-php/        # app respondiendo
# el navegador muestra datos REALES de tu MariaDB
```

> Este mismo stack lo levantarás en tu VPS real en el caso 31.
