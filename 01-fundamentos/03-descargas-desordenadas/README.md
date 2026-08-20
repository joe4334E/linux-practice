# 🐧 Caso 03 — Descargas Desordenadas

## 🎭 Situación

El semestre está por terminar y tu carpeta de Descargas parece una bomba explotada. Durante cinco meses descargaste todo sin pensar: PDFs de materias, capturas de pantalla, fotos de la universidad, música para estudiar, ejercicios comprimidos, documentos de trabajo y archivos de todo tipo. Ya ni encuentras lo que buscas.

Hoy necesitas entregar un informe final, pero el archivo está sepultado entre 30 archivos de distintos formatos. Tu disco duro también está casi lleno y necesitas hacer limpieza. Decidiste organizar todo por tipo de archivo para que esto no vuelva a pasar.

## 🎯 Misión

Organizar los ~30 archivos de la carpeta `descargas/` en subcarpetas clasificadas por tipo de archivo, usando comodines para mover múltiples archivos de golpe.

## 📋 Objetivos

- [ ] Crear subcarpetas por tipo de archivo: documentos/, imagenes/, texto/, musica/, comprimidos/
- [ ] Mover todos los PDFs y DOCX a documentos/
- [ ] Mover todos los PNG y JPG a imagenes/
- [ ] Mover todos los TXT a texto/
- [ ] Mover todos los MP3 a musica/
- [ ] Mover todos los ZIP a comprimidos/
- [ ] Practicar el uso de comodines (*, *.ext) para operaciones masivas

## 🚫 Restricciones

- Solo puedes usar la terminal de comandos
- No está permitido usar interfaces gráficas
- No puedes crear scripts automatizados
- Solo puedes usar los comandos vistos en clase: `mkdir`, `mv` y comodines
- No puedes instalar programas adicionales
- Debes usar comodines para demostrar dominio de la herramienta

## 📁 Situación inicial

La carpeta `descargas/` contiene 30 archivos mezclados sin orden:

```
descargas/
├── informe_final.pdf
├── manual_linux.pdf
├── articulo_investigacion.pdf
├── guia_ejercicios.pdf
├── libro_texto.pdf
├── presentacion_clase.pdf
├── grafico_ventas.png
├── captura_pantalla.png
├── diagrama_flujo.png
├── logo_universidad.png
├── esquema_red.png
├── foto_grupo.jpg
├── imagen_fondo.jpg
├── foto_laboratorio.jpg
├── selfie_campus.jpg
├── notas_clase.txt
├── recordatorios.txt
├── lista_compras.txt
├── direccion_ip.txt
├──密码.txt
├── ensayo_final.docx
├── informe_practica.docx
├── curriculo.docx
├── carta_presentacion.docx
├── cancion_tema1.mp3
├── podcast_episodio5.mp3
├── audioguia.mp3
├── respaldo_fotos.zip
├── proyecto_final.zip
└── materiales_clase.zip
```

## ✅ Resultado esperado

```
descargas/
├── documentos/
│   ├── informe_final.pdf
│   ├── manual_linux.pdf
│   ├── articulo_investigacion.pdf
│   ├── guia_ejercicios.pdf
│   ├── libro_texto.pdf
│   ├── presentacion_clase.pdf
│   ├── ensayo_final.docx
│   ├── informe_practica.docx
│   ├── curriculo.docx
│   └── carta_presentacion.docx
├── imagenes/
│   ├── grafico_ventas.png
│   ├── captura_pantalla.png
│   ├── diagrama_flujo.png
│   ├── logo_universidad.png
│   ├── esquema_red.png
│   ├── foto_grupo.jpg
│   ├── imagen_fondo.jpg
│   ├── foto_laboratorio.jpg
│   └── selfie_campus.jpg
├── texto/
│   ├── notas_clase.txt
│   ├── recordatorios.txt
│   ├── lista_compras.txt
│   ├── direccion_ip.txt
│   └──密码.txt
├── musica/
│   ├── cancion_tema1.mp3
│   ├── podcast_episodio5.mp3
│   └── audioguia.mp3
└── comprimidos/
    ├── respaldo_fotos.zip
    ├── proyecto_final.zip
    └── materiales_clase.zip
```

## 💡 Pistas

1. **Piensa en patrones, no en archivos individuales**: En lugar de mover un archivo a la vez, ¿qué tienen en común los archivos que deberían ir juntos? Los comodines te permiten seleccionar todos los archivos con la misma extensión de una sola vez.

2. **Los comodines funcionan con `mv` igual que con otros comandos**: Si escribes `mv *.pdf carpeta/`, estás diciendo "mueve todos los archivos que terminan en .pdf a esa carpeta". Prueba a usar este patrón para cada tipo de archivo.

3. **Necesitas crear las carpetas primero**: `mv` no crea carpetas destino. Usa `mkdir` para crear cada subcarpeta antes de mover archivos. Si intentas mover a una carpeta que no existe, obtendrás un error.

## 🧪 Verificación

```bash
# Verificar que no quedan archivos en la raíz
ls descargas/
# Deberías ver solo carpetas: documentos/ imagenes/ texto/ musica/ comprimidos/

# Contar archivos en cada carpeta
ls descargas/documentos/   # Debería mostrar 10 archivos (6 PDFs + 4 DOCX)
ls descargas/imagenes/     # Debería mostrar 9 archivos (5 PNGs + 4 JPGs)
ls descargas/texto/        # Debería mostrar 5 archivos (5 TXTs)
ls descargas/musica/       # Debería mostrar 3 archivos (3 MP3s)
ls descargas/comprimidos/  # Debería mostrar 3 archivos (3 ZIPs)

# Contar total
find descargas/ -type f | wc -l
# Debería mostrar 30 archivos
```

## 🏆 Criterio de finalización

La descarga está organizada cuando:

- [ ] Existen exactamente 5 subcarpetas dentro de `descargas/`
- [ ] Cada archivo está en la subcarpeta que le corresponde según su extensión
- [ ] No hay archivos sueltos en la raíz de `descargas/`
- [ ] Se utilizó al menos un comodín para mover archivos en lote
- [ ] La cantidad total de archivos en subcarpetas es 30

