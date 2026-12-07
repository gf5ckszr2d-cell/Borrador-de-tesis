# Encargo de cierre de Work para Codex

**Lote de cierre documental — solicitado por el investigador.** Trabajar en local donde están Vivado, sus resultados y los registros originales; sincronizar el borrador en `revision-metodologia-requerimientos`. Proteger cambios locales y no crear ramas. Consultar `gf5ckszr2d-cell/tesis-star-tracker` como fuente técnica; mantener el RTL y el bitstream ensayado.

La tesis evalúa la factibilidad técnica de la arquitectura implementada. Presentar el funcionamiento y los resultados de esa arquitectura desde la adquisición hasta la actitud. Evitar la narración de modificaciones sucesivas; los registros de desarrollo quedan como respaldo en anexos o repositorio.

## 1. Evidencias visuales prioritarias

Obtener las siguientes evidencias puntuales, con fondo blanco nativo de Vivado/XSim, texto oscuro legible, buen contraste, encuadre ajustado y resolución suficiente para impresión. Utilizar la configuración efectivamente ensayada; conservar fuente y procedencia. No reconstruir capturas con IA ni alterar señales.

| Archivo en el borrador | Contenido | Destino |
|---|---|---|
| `figuras/vivado_zynq_disparo.png` | Diseño de bloques Zynq: disparo hacia adquisición y conexión necesaria para comprender la interfaz. Encuadrar esa ruta; omitir el observador de depuración del encuadre, sin editar el hardware. | Cap. 4.2, inclusión automática |
| `figuras/vivado_entrada_qvga.png` | Conexionado de entrada: PCLK, VSYNC, HREF, bus de datos y módulo de captura. Esquemático acotado; evitar el diseño completo. | Cap. 4.2, inclusión automática |
| `figuras/xsim_captura_qvga.png` | Traza QVGA que muestre escritura en memoria y disponibilidad del cuadro; señales y escala reales. Reutilizar traza existente o ejecutar únicamente el testbench representativo si es indispensable para recuperar la captura. | Cap. 3.6, reemplazo de antigua figura 3.13 |
| `figuras/fotos_reales/01_banco_g5.jpg` (o PNG) | Fotografía real del banco con monitor G5, cámara y soporte. Recuperar de archivos locales o repositorio. | Cap. 3.7, inclusión automática |
| `figuras/fotos_reales/02_detalle_camara_fpga.jpg` (o PNG) | Fotografía real de OV7670, soporte y Arty Z7-10. | Cap. 3.7, inclusión automática |

Las fotografías `montaje.png` (Nexys) y `asesoria_banco_g5.jpg` (interfaz del generador) no sustituyen el montaje final. Si una fotografía auténtica no se encuentra, informar la ruta ausente al investigador. Puede proceder con las demás.

## 2. Resultados del capítulo 4

Priorizar las evidencias que complementan las cinco etapas con datos reales.

- Recuperar los registros de verificación/calibración de centroides, si existen localmente: estímulo o imagen real, coordenadas de referencia y coordenadas obtenidas, unidades, error y condiciones. Distinguir detección de identificación y conservar el origen de los datos. Incorporar los resultados útiles al apartado de centroides; no repetir pruebas ni confundir una verificación digital con exactitud física.
- Generar una sola figura explicativa de P001 a partir de `foto.png` y `resultado.json` de la campaña aleatoria (superposición exacta de los nueve centroides y sus ocho asociaciones; destacar el centroide sin ID). Guardar en `figuras/p001_centroides_asociaciones.png`, insertar en cap. 4.2 junto a la tabla existente y citar el registro. Mantener la imagen original; usar marcas y etiquetas legibles, sin inventar correspondencias.
- Para adquisición/preprocesamiento y actitud, aprovechar la evidencia XSim representativa y los datos físicos existentes. Resumir resultados de cada etapa mediante una tabla de verificación con entrada, salida observada y fuente, si permite completar RF-01, RF-02, RF-03, RF-05 y RF-06. No producir capturas por cada submódulo.
- Recuperar los informes del bitstream final: utilización (LUT, FF, BRAM, DSP y capacidad disponible), Timing Summary (WNS, WHS, caminos fallidos), cobertura XDC, CDC, DRC y ruteo. Guardar los originales en `evidencias/codex/cierre/` (o enlazar rutas versionadas si ya están en el repositorio técnico). Actualizar cap. 4.5 y Anexo F con los números verificables. Sustituir la captura histórica de timing si se obtiene una captura blanca legible del informe de la misma corrida. No regenerar el bitstream para fabricar evidencia de la corrida pasada.

## 3. Cierre de verificación y trazabilidad

El DOE confirmatorio de 216 solicitudes y el ensayo complementario de 100 solicitudes ya están incorporados. No repetir campañas ni modificar umbrales K1 (RMSE ≤ 1°), K2 (≥ 90 %; 195/216) y K3 (procesamiento ≤ 10 ms).

| Requerimiento | Evidencia imprescindible que falta localizar o comprobar |
|---|---|
| RI-01 | Fuentes RTL efectivas del anclaje interior, jerarquía y asignación funcional a PL frente al BIT ensayado. Diferenciar el disparo/registro externo y el observador de depuración. |
| RD-01 / LAP-01 | Documentos y medidas de calibración geométrica, resolución o incertidumbre de referencia. Recalcular solo con información demostrable. |
| RD-02 / LAP-02 | Registros individuales de las 216 solicitudes: integridad de respuesta, correspondencias y contraste externo cuando sea posible. La bandera interna sola no acredita toda la aceptación. |
| RD-03 / LAP-03 | Configuración real de intentos y timeout, evidencia de terminación ante cuadro incompleto y ausencia de sincronización. Revisar registros y pruebas ya efectuadas; P052 acredita rechazo de identificación. Si falta un ensayo de fallo, identificar exactamente cuál y qué falta para realizarlo. |
| RD-03a / LAP-03 | Confirmar eventos de inicio y fin de los contadores, reloj y conversión de ciclos. Mantener máximo observado como dato experimental. |
| RI-02 / RI-03 | Informes de la misma corrida y trazabilidad al bitstream; comprobar restricciones y recursos. |

BIT ensayado SHA-256: `d1ee696aaa698d1e4bdace825e4df4852ae2823ecac127f8d475dd7c88da98af`.

## 4. Entrega

Proceder de pocos en pocos: primero las tres capturas y fotografías disponibles; después informes y evidencia de centroides; finalmente verificación documental. Registrar en `evidencias/codex/cierre/MANIFIESTO.md` el archivo, origen, commit o ruta local, corrida, resultado y limitación. Actualizar los apartados afectados y matrices únicamente con datos comprobados. Mantener los requerimientos establecidos.

Compilar el PDF, verificar presentación visual, referencias y numeración. Hacer commits descriptivos y push a la rama indicada. Si falta evidencia, consignar concretamente el impedimento y terminar los demás puntos. No generar informes independientes, capturas masivas o una historia de optimización.

## Referencias de las campañas

- [DOE final: 216 solicitudes](https://github.com/gf5ckszr2d-cell/tesis-star-tracker/tree/c382ff604ac11de418d9bc86e3cf58b9919049ab/Documentacion/Ensayos_G5/DoE_02/Resultado_final).
- [100 orientaciones aleatorias](https://github.com/gf5ckszr2d-cell/tesis-star-tracker/tree/acce64042f7b47f9852628a81373965b85fdcfe9/Documentacion/Ensayos_G5/Piloto_aleatorio_100).
- [Lote 01 archivado](evidencias/codex/lote-01/MANIFIESTO.md): conservar como respaldo de desarrollo. El esquemático general de miles de celdas queda descartado por ilegibilidad.
