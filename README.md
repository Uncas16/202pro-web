# 202 Producciones · propuesta de rediseño

Sitio de una sola página (HTML, CSS y JS sin dependencias) con la línea visual de [202pro.com](https://202pro.com/)
y la estructura y la información de [snowentertainment.com.ar](https://snowentertainment.com.ar/):
portada con cifras, agenda de shows con filtros, nosotros, talentos, zona audiovisual, alcance y contacto.

## Cómo actualizar

1. Edita `_fuente/datos.json` (shows, talentos y videos) o `_fuente/plantilla.html` (textos y estilos).
2. Ejecuta `python3 _fuente/construir.py`, que regenera `index.html`.
3. Publica los cambios en `main`; GitHub Pages sirve la raíz del repositorio.

El formulario de contacto abre WhatsApp con el mensaje armado (no necesita servidor).
