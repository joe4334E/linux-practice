# Caso 28 — Vercel CLI

Deploy sin tocar el navegador: solo terminal.

## Tareas

- [ ] `npm install -g vercel`
- [ ] `vercel login`
- [ ] Deploy del sitio desde la carpeta `web/`
- [ ] Obtener URL `.vercel.app` en producción (`vercel --prod`)

## Verificación

```bash
vercel ls                    # deployment listado
curl -I https://tu-proyecto.vercel.app
```
