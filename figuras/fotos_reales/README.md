# Fotografías reales — incorporar desde VS Code

Colocar las dos fotografías en esta carpeta de la rama `revision-metodologia-requerimientos`. No hace falta editar `cap_3.tex` ni los archivos .tex de esta carpeta.

| Nombre exacto (usar JPG o PNG) | Qué debe mostrar |
|---|---|
| `01_banco_g5.jpg` / `01_banco_g5.png` | Vista general real: monitor G5, cámara orientada al monitor, FPGA y disposición del montaje. |
| `02_detalle_camara_fpga.jpg` / `02_detalle_camara_fpga.png` | Detalle real: OV7670, su soporte/conexión y Arty Z7-10. |

Usar una sola extensión por fotografía, en minúsculas; si existen ambas, se utiliza JPG. Si falta una foto, LaTeX mantiene el espacio reservado. Si se agrega, LaTeX la incorpora al compilar y conserva la numeración de la figura. Usar imágenes nítidas, de la configuración real y sin datos privados. No es necesario fotografiar cada componente individualmente. La foto documenta el montaje, no sustituye medidas físicas de calibración.

Agregar los archivos a Git, hacer commit y push a la misma rama para actualizar el PDF mediante la compilación configurada. No modificar ninguna otra sección.
