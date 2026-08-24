# Caso 26 — MongoDB y MERN Completo

La otra BD famosa + tu primer stack MERN funcionando.

## Tareas

- [ ] Instalar MongoDB Community (repo oficial, no apt directo)
- [ ] Activar servicio: `systemctl enable --now mongod`
- [ ] Con `mongosh`: crear base `pyme`, colección e insertar documentos
- [ ] Crear usuario de la BD con rol asignado
- [ ] Conectar `api-node/` a Mongo (driver o mongoose) con variable de entorno para la URI
- [ ] Probar CRUD completo con `curl`

## Verificación

```bash
systemctl is-active mongod
mongosh --eval "show dbs"
curl localhost:3000/api/items     # datos reales de Mongo
```

> MERN = MongoDB + Express + React (caso 25) + Node.
