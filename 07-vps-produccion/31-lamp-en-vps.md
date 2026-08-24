# Caso 31 — LAMP en Tu VPS

Apache + MariaDB + PHP corriendo en TU servidor con la app del proyecto-guiado.

## Tareas

- [ ] Instalar apache2, mariadb-server, php + php-mysql
- [ ] `mysql_secure_installation`
- [ ] Crear base de datos + usuario dedicado
- [ ] Importar `db.sql` de `api-php/`
- [ ] Desplegar la app en `/var/www/html`
- [ ] Abrir puerto 80 en ufw

## Verificación

```bash
systemctl is-enabled apache2
curl http://TU-IP/           # app PHP leyendo de la BD
```
