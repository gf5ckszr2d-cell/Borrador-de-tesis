# Encargos técnicos de Work para Codex — ejecución mínima

Rama de tesis: `revision-metodologia-requerimientos`. Implementación: `gf5ckszr2d-cell/tesis-star-tracker`.

## Punto de entrada para el próximo encargo del investigador

Al recibir el encargo de cierre, comenzar por recuperar archivos existentes. El capítulo 4, las conclusiones y el PDF ya incluyen las 216 solicitudes confirmatorias y las 100 complementarias. Mantener ambos denominadores.

| Prioridad | Evidencia que recuperar | Comprobación antes de incorporarla |
|---|---|---|
| 1 | Dos vistas del banco final, si ya están publicadas | Registrar repositorio, commit y ruta. Comprobar visualmente el monitor G5 y el soporte en la vista general, y cámara y Arty Z7-10 en el detalle. Conservar la procedencia al vincularlas a las rutas que lee LaTeX. |
| 2 | Informes de implementación de la corrida del BIT ensayado | Vincular dispositivo, corrida y huella del BIT con utilización, timing, cobertura de restricciones, ruteo y DRC. |
| 3 | Archivos individuales disponibles del DOE y calibración | Vincular cada trama y correspondencia con su solicitud para LAP-02. Para LAP-01 recuperar mediciones geométricas y resolución o incertidumbre de sus referencias. |
| 4 | Configuración efectiva de reintento y timeout y evidencia existente ante fallo de adquisición | Identificar la versión y el evento terminal. P052 documenta un rechazo posterior a la adquisición por ausencia de coincidencias. |

La revisión visual de las imágenes del borrador identificó `figuras/montaje.png` como una prueba con placa Nexys y cámara en mano, y `figuras/asesoria_banco_g5.jpg` como una captura del generador. Ninguna acredita el montaje físico final. Si se localiza solo una vista auténtica, incorporar esa vista e identificar la restante. Para cada evidencia recuperada, devolver la ruta verificable y el requerimiento que permite cerrar. Si un original no está disponible, dejar constancia de esa limitación. No repetir campañas ni ejecutar síntesis para producir capturas.

## Capturas puntuales solicitadas para la tesis

Abrir la configuración correspondiente al bitstream ensayado. Exportar con fondo blanco nativo, letras y redes oscuras, encuadre legible y sin la interfaz sobrante. Guardar la procedencia (proyecto, fuente, revisión, tipo de vista y señales). LaTeX incorpora automáticamente los PNG siguientes.

- `figuras/vivado_zynq_disparo.png`: diseño de bloques Zynq y conexión de disparo hacia adquisición. Centrar el encuadre en esa conexión. Omitir del encuadre el observador de depuración, sin editar el diseño.
- `figuras/vivado_entrada_qvga.png`: detalle de entrada al módulo de captura con PCLK, VSYNC, HREF y bus de datos identificables. Evitar el esquemático general.
- `figuras/xsim_captura_qvga.png`: usar una traza QVGA existente, marcar escrituras y el evento de cuadro disponible. Indicar el estímulo y la escala. Si no hay traza verificable, registrar la limitación.

No se requiere otra captura de centroides: P001 aporta la imagen física, coordenadas y asociaciones. Estos tres archivos son el encargo gráfico cuando el investigador indique comenzar; conservar los originales históricos en el repositorio.

## Lote 01 — cerrado tras revisión de Work (2026-12-06)

| Evidencia | Decisión |
|---|---|
| C01-01 Diseño de bloques PS/PL | Conservar como respaldo de integración. No insertar como evidencia final: la vista advierte referencias de módulos desactualizadas y la revisión local contiene cambios sin confirmar; existe una captura histórica en la tesis. |
| C01-02 Jerarquía RTL elaborada | Conservar como respaldo de jerarquía. No repetir ni insertar como prueba de conformidad de un bitstream. La lista de archivos y esquema funcional de la tesis ya explican la cadena. |
| C01-03 Esquemático general de adquisición/BRAM | **Cancelado.** La vista de 15 636 celdas y 16 702 redes no es legible; no aporta más que el diagrama funcional y la descripción RTL existentes. No invertir más tiempo en recuperarlo. |

Los originales y las limitaciones permanecen en [evidencias/codex/lote-01](evidencias/codex/lote-01/MANIFIESTO.md). No se atribuyen al commit técnico 28888116 ni al bitstream confirmatorio.

## DOE final incorporado (6 de diciembre de 2026)

Fuente: [campaña de 216 solicitudes](https://github.com/gf5ckszr2d-cell/tesis-star-tracker/tree/c382ff604ac11de418d9bc86e3cf58b9919049ab/Documentacion/Ensayos_G5/DoE_02/Resultado_final). SHA-256 BIT: d1ee696aaa698d1e4bdace825e4df4852ae2823ecac127f8d475dd7c88da98af. Los resultados agregados ya fueron incorporados; no repetir el DOE ni modificar criterios para obtener un resultado distinto. Las 100 tomas aleatorias complementarias ya se ejecutaron y publicaron en [Piloto_aleatorio_100](https://github.com/gf5ckszr2d-cell/tesis-star-tracker/tree/acce64042f7b47f9852628a81373965b85fdcfe9/Documentacion/Ensayos_G5/Piloto_aleatorio_100); sus resultados se integraron por separado. No repetirlas.

Cuando el investigador autorice un lote de cierre, recuperar únicamente evidencia existente del bitstream final: fuentes RTL efectivas del anclaje interior, registros individuales de correspondencias y tramas para LAP-02, documentos/imágenes y datos del ajuste geométrico para LAP-01, y evidencia de terminación ante fallo si está disponible. Si falta evidencia, indicar concretamente qué falta; no inventar datos ni iniciar simulaciones o cambios de RTL sin autorización.

## Siguiente evidencia técnica indispensable — en espera de autorización y configuración final

Si el investigador confirma que la implementación de aceptación está congelada y pide ejecutar el siguiente encargo, recuperar **solo los informes finales de Vivado que ya existan** del mismo dispositivo, proyecto y bitstream:

- Informe de utilización de recursos, para RI-02.
- Informe de Timing Summary (WNS, WHS y caminos fallidos), y DRC/estado de ruteo si están disponibles, para RI-03.

Entregar los archivos originales y un resumen breve de la revisión, identificación de la corrida y correspondencia con el bitstream. Una captura del resumen de implementación es opcional, únicamente si es legible y complementa los informes; no producir capturas de esquemáticos ni ejecutar una nueva corrida para generar una imagen. Si no existe evidencia de la configuración final, informar el impedimento y detenerse. No editar el RTL ni el documento. No presentar resultados de una revisión anterior como finales.

## Fotografías reales del investigador

Cuando se identifiquen los originales, Codex o el investigador los coloca en [figuras/fotos_reales](figuras/fotos_reales/README.md) y LaTeX las incorpora al recompilar automáticamente, sustituyendo el espacio reservado:

- Vista general del banco G5.
- Detalle de la OV7670, soporte y Arty Z7-10.

El inventario [FIGURAS_PENDIENTES.md](FIGURAS_PENDIENTES.md) solo conserva posibles evidencias futuras; no constituye una lista a ejecutar. No generar fotografías artificiales o imágenes representativas de hardware inexistente.
