# Caso 24 — Composer y Laravel

El framework PHP más usado, conectado a TU MariaDB.

## Tareas

- [ ] Instalar Composer (instalador oficial)
- [ ] Extensiones PHP requeridas por Laravel (`php-mbstring`, `php-xml`, etc.)
- [ ] `composer create-project laravel/laravel mi-tienda`
- [ ] Configurar `.env`: `DB_CONNECTION=mysql` + credenciales de tu usuario del caso 22
- [ ] `php artisan migrate` — tablas en TU base `tienda`
- [ ] Crear una ruta + vista mínima y probarla
- [ ] `php artisan serve` y recorrer la app

## Verificación

```bash
php artisan route:list
curl -I localhost:8000        # app Laravel corriendo
mariadb -u tienda_user -p tienda -e "SHOW TABLES;"   # migraciones aplicadas
```
