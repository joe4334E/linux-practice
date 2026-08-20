# 🐧 Caso 02 — El Proyecto Desaparecido

## 🎭 Situación

Estás trabajando en tu tesis de licenciatura sobre "Impacto de la Inteligencia Artificial en la Educación Superior". Durante el fin de semana, mientras intentabas reorganizar tu computadora, algo salió mal: moviste archivos sin pensar demasiado y ahora los capítulos, referencias, metodología, gráficos y anexos de tu proyecto están repartidos en carpetas aleatorias. No sabes exactamente dónde quedó cada archivo.

El directorio de tu proyecto ahora parece una ensalada de archivos: hay borradores mezclados con fotos, referencias en carpetas de descargas temporales, y la portada está perdida en algún lado. Tienes una reunión con tu asesor el jueves y necesitas recuperar el orden urgentemente.

## 🎯 Misión

Reconstruir la estructura correcta del proyecto de tesis encontrando todos los archivos dispersos y organizándolos en la jerarquía adecuada dentro de una carpeta `tesis/`.

## 📋 Objetivos

- [ ] Localizar todos los archivos del proyecto dispersos en distintas carpetas
- [ ] Crear la estructura de carpetas correcta para una tesis
- [ ] Mover cada archivo a su ubicación apropiada
- [ ] Mantener la carpeta `notas_clase/` intacta fuera de `tesis/`
- [ ] Practicar con rutas absolutas y relativas

## 🚫 Restricciones

- Solo puedes usar la terminal de comandos
- No está permitido usar interfaces gráficas
- No puedes crear scripts automatizados
- Solo puedes usar los comandos vistos en clase: `cd`, `ls`, `mkdir`, `mv`
- No puedes instalar programas adicionales

## 📁 Situación inicial

Los archivos del proyecto están dispersos en varias carpetas:

```
proyecto/
├── documentos_viejos/
│   ├── capitulo1_borrador.txt
│   ├── referencia_apa.txt
│   └── fotos/
│       └── grafico_estadistico.png
├── descargas_temp/
│   ├── introduction.docx
│   ├── marco_teorico_v2.txt
│   └── resultados_parcial.txt
├── escritorio/
│   ├── portada_proyecto.txt
│   ├── conclusiones_draft.txt
│   └── agenda/
│       └── cronograma_entregas.txt
├── backup erroneo/
│   ├── metodologia.txt
│   ├── abstract.txt
│   └── anexos/
│       ├── encuesta_resultados.txt
│       └── entrevista_transcripcion.txt
└── notas_clase/
    └── idea_proyecto.txt
```

## ✅ Resultado esperado

```
proyecto/
├── tesis/
│   ├── capitulos/
│   │   ├── capitulol.txt
│   │   ├── marco_teorico.txt
│   │   └── conclusiones.txt
│   ├── intro/
│   │   ├── introduction.docx
│   │   └── abstract.txt
│   ├── metodologia/
│   │   └── metodologia.txt
│   ├── resultados/
│   │   └── resultados_parcial.txt
│   ├── referencias/
│   │   └── referencia_apa.txt
│   ├── anexos/
│   │   ├── encuesta_resultados.txt
│   │   └── entrevista_transcripcion.txt
│   ├── graficos/
│   │   └── grafico_estadistico.png
│   ├── portada.txt
│   └── cronograma_entregas.txt
└── notas_clase/
    └── idea_proyecto.txt
```

## 💡 Pistas

1. **Explora antes de actuar**: Usa `ls` con distintas carpetas para encontrar dónde está cada archivo. Recuerda que puedes ver el contenido de subcarpetas con `ls carpeta/subcarpeta`.

2. **Crea la estructura completa primero**: Antes de mover archivos, crea todas las subcarpetas dentro de `tesis/` con `mkdir`. Piensa en la jerarquía: capitulos/, intro/, metodologia/, etc.

3. **Ten cuidado con los nombres**: Algunos archivos tienen nombres que no coinciden exactamente con el destino. Por ejemplo, `capitulo1_borrador.txt` debe ir a `capitulos/` y renombrarse como `capitulol.txt`. Usa `mv ruta_origen ruta_destino/nuevo_nombre`.

## 🧪 Verificación

```bash
# Verificar la estructura final
ls -R proyecto/tesis/
ls proyecto/notas_clase/

# Verificar que no quedan archivos en las carpetas originales
ls proyecto/documentos_viejos/
ls proyecto/descargas_temp/
ls proyecto/escritorio/
ls "proyecto/backup erroneo/"

# Contar archivos totales
find proyecto/ -type f | wc -l
# Debería mostrar 14 archivos
```

## 🏆 Criterio de finalización

El proyecto está completo cuando:

- [ ] Existe la carpeta `tesis/` con todas sus subcarpetas
- [ ] Cada archivo está en la subcarpeta que le corresponde
- [ ] Los archivos están renombrados correctamente (sin sufijos como _borrador, _draft, _v2)
- [ ] `notas_clase/` sigue intacta fuera de `tesis/`
- [ ] Las carpetas originales (`documentos_viejos/`, `descargas_temp/`, etc.) están vacías

