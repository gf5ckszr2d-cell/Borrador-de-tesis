# Encargos técnicos de Work para Codex

Rama de tesis: `revision-metodologia-requerimientos`  
Repositorio de implementación: `gf5ckszr2d-cell/tesis-star-tracker`  
Referencia técnica consultada: `28888116abf03152111b331518ac2aabab67d391`  
Fecha de apertura: 2026-12-06

## Lote 01 — Capturas reales de la integración en Vivado
**Estado: ACTIVO — pendiente de ejecución y revisión.**

**Objetivo:** recuperar tres evidencias legibles de la configuración real de Arty Z7-10, que permitan relacionar la propuesta de arquitectura con el proyecto técnico. Este primer lote es deliberadamente pequeño. El capítulo 1 seguirá usando su esquema conceptual de caja negra; las capturas técnicas corresponden principalmente al capítulo 3 y al Anexo B.

### Preparación
1. Comprobar el estado de ambos repositorios, la revisión y la versión de Vivado instalada. Consultar la rama de tesis indicada; no tomar la rama main del borrador como fuente de criterios.
2. Abrir el proyecto existente en Vivado, preferiblemente en una copia de trabajo aislada si la herramienta necesita regenerar archivos:
   `Tesis_definitiva/Tesis_definitiva/Tesis_definitiva.xpr`
3. Verificar que el dispositivo y top elaborados corresponden a la configuración que se documenta. El XPR de referencia declara `design_1_wrapper` como top y utiliza `design_1` con `top_star_tracker`. Si la revisión local es diferente, no restaurarla ni modificarla automáticamente: registrar la diferencia y usar la que pueda identificarse con certeza o marcar la evidencia pendiente.
4. No iniciar síntesis, implementación, programación de placa ni nuevas pruebas físicas. Puede abrirse el diseño de bloques, el diseño elaborado o un checkpoint ya existente para visualizarlo. Si no está disponible, documentar el impedimento; no sustituirlo por una recreación.

### Entregables (máximo tres imágenes)
| ID | Archivo | Captura requerida | Destino sugerido |
|---|---|---|---|
| C01-01 | `01_diseno_bloques_ps_pl.png` | Abrir el Block Design real de Vivado. Mostrar `design_1`, procesador Zynq, bloque RTL de la cadena y conexiones relevantes de reloj, disparo/registro e interfaz. Ajustar zoom para que los nombres sean legibles. No inferir asignación funcional únicamente del dibujo. | 3.4.5 Arquitectura general; apoyo a RI-01. |
| C01-02 | `02_jerarquia_rtl.png` | Capturar la jerarquía de diseño elaborada, expandiendo el wrapper y el bloque `top_star_tracker` hasta mostrar la integración funcional, incluyendo los bloques de captura/centroides, identificación y actitud que realmente estén presentes. No presentar archivos sueltos como instancias elaboradas. | 3.6 Integración de la arquitectura; Anexo B, jerarquía RTL. |
| C01-03 | `03_esquema_adquisicion_bram.png` | Abrir el schematic del diseño elaborado y enfocar la ruta de adquisición, `captura_y`, `guardar_imagen`, BRAM y señales de control realmente visibles; priorizar la legibilidad y las fronteras de datos y reloj. Si no se puede mostrar en una sola vista, entregar la vista más representativa y explicar qué no se observa. | 3.5.1 Adquisición; Anexo D. |

### Calidad y trazabilidad
- Imágenes originales de Vivado, PNG, preferiblemente al menos 1920 px de ancho cuando la pantalla lo admita. Capturar con un zoom adecuado; no ampliar artificialmente una imagen borrosa ni dibujar señales que no existen.
- Evitar menús emergentes, datos personales, rutas locales sensibles y paneles irrelevantes. Conservar la identificación del diseño y las conexiones necesarias. Se admite recorte para legibilidad, sin alterar información técnica.
- No presentar una captura de la interfaz como demostración de cumplimiento, cierre temporal, validez física ni evidencia confirmatoria del DOE. No atribuir al RTL de referencia la política acotada de timeout sin evidencia.
- Guardar cada imagen en `evidencias/codex/lote-01/` dentro del repositorio de tesis. Crear `MANIFIESTO.md` en esa misma carpeta, sin incluir resultados inventados. Para cada ID registrar: estado (obtenida/pendiente), nombre, revisión Git de implementación, XPR o checkpoint, top, dispositivo, versión de Vivado, fecha, vista utilizada, descripción de lo que demuestra y sus limitaciones, y destino sugerido. Si no es posible obtener alguna captura, dejar constancia de la causa exacta y no generar una imagen sustitutiva.
- Entregar la ruta de los archivos y un resumen mínimo de los tres estados. Si el investigador solicita publicar el lote, subir únicamente esa carpeta a la rama de revisión, mediante commit descriptivo y sin modificar archivos de tesis; conservar el trabajo local en caso contrario. El investigador y Work revisarán primero la calidad de las capturas y decidirán dónde insertarlas.

### Criterio de cierre
Al terminar las tres tareas (o registrar impedimentos concretos), detenerse. No iniciar otros lotes ni modificar el presente plan. Mantener los archivos de evidencia separados del PDF. El siguiente lote se definirá después de la revisión del investigador.

## Backlog — no ejecutar todavía
- Evidencias de las etapas, simulaciones XSim y diagramas complementarios.
- Reportes de utilización, restricciones temporales y cierre de implementación.
- Banco experimental, calibración, pruebas de aceptación y DOE.

Consultar [FIGURAS_PENDIENTES.md](FIGURAS_PENDIENTES.md) para el inventario completo. Cada lote posterior tendrá su propia autorización y entregables acotados.
