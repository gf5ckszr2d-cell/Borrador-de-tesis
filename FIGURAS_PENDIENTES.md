# Evidencias técnicas para complementación documental — Fase 2

 > **Inventario de referencia, no lista de trabajo.** Lote 01 cerrado; no hay lote activo. No recuperar capturas de cada submódulo ni duplicar diagramas de elaboración propia. Consultar [TAREAS_CODEX.md](TAREAS_CODEX.md) únicamente para encargos autorizados. Las fotografías son aportadas por el investigador.

Rama de edición documental: revision-metodologia-requerimientos. Fuente de referencia consultada: tesis-star-tracker, commit 28888116abf03152111b331518ac2aabab67d391.

Las figuras y evidencias existentes se mantienen con referencia a su versión. Las tareas siguientes corresponden al bitstream y banco confirmatorios. No se deben fabricar capturas ni resultados. No modificar RTL durante la dirección documental; la ejecución técnica requiere autorización del investigador.

| Prioridad | Destino | Evidencia solicitada a Codex | Fuente o criterio |
|---|---|---|---|
| 1 | Sección 3.5.1; Anexos D/E; LAP-03 | Verificar la política de captura de un intento inicial y máximo un reintento; proponer el valor de timeout según perfil y comprobar estado de invalidez, datos incompletos y ausencia de VSYNC. Registrar configuración, ciclos y casos de prueba. | RTL de captura y memoria en Tesis_definitiva/Tesis_definitiva/Tesis_definitiva.srcs/sources_1/new; cambios técnicos solo previa autorización. |
| 1 | Anexos B/D, RI-01 | Jerarquía elaborada con unidad superior, instancias, archivo y función; asignación PL/PS, XPR, XDC, ROM, ID de revisión y huella del BIT. | Tesis_definitiva/Tesis_definitiva/Tesis_definitiva.xpr; fuentes new e imports/fuentes. |
| 1 | Secciones 3.5–3.6; Anexos C/E | Diagrama actualizado por bloque de la versión confirmatoria: adquisición y máquina de estados, BRAM, umbral, agrupamiento de ocho vecinos, momentos, ID por pares y TRIAD; trazas representativas no una imagen por submódulo. | Diagramas archivados: Tesis_definitiva/Integracion_estelar/01_identificacion/diagramas/ y 04_actitud/diagramas/. |
| 1 | Anexos D/E, LAP-03 | XSim integrado con estímulo DVP conocido, marcas t0 a t3, inicio/fin por fase, salida y validez; registro de peor caso y presupuesto de ciclos de búsqueda, operaciones y esperas dentro del dominio. | Documentacion/Ensayos_G5/Informes/latencia_fpga.md; Tesis_definitiva/Integracion_estelar/tb_actitud.vhd y tb_identificacion.vhd. |
| 1 | Sección 3.7; Anexo G | Fotografías reales del montaje G5 actual, con cámara, pantalla, distancia, soporte y enlaces; instrumentos de calibración, imágenes de control y tabla de medidas. Verificar pose, referencia y correspondencias independientemente, no usar valores nominales como evidencia calibrada. | Generador_G5/configuracion_banco.json; Documentacion/Geometria_patron; registros locales del investigador. |
| 1 | Anexo F; RI-02/RI-03 | Informes Vivado del mismo bitstream confirmatorio: utilización, DRC, WNS/WHS, cobertura XDC y CDC, estado de ruteo; justificar caminos y excepciones. | Tesis_definitiva/Integracion_estelar/05_actitud_posruteo (referencia anterior). |
| 2 | Anexo H/I/J; capítulo 4 | Preparar registro y scripts para DOE de 216 solicitudes (36 × 6), incluyendo intentos internos bajo el mismo ID, clasificación LAP-02 y valores K1/K2/K3; verificar los conteos y estados. Los pilotos de 100 se conservan como evidencia de desarrollo. | Documentacion/Ensayos_G5/Datos y protocolo H/I de la tesis; los documentos históricos de implementación no son la línea base de aceptación. |
| 2 | Capítulo 4, figuras de resultados | Recuperar evidencia imagen/centroides/asociaciones/cuaternión por ID y preparar gráficas de distribución/pose; distinguir bandera interna y validez verificada, tiempos de adquisición y de proceso. | JSONL de los pilotos y registros originales del equipo de ensayo; resultados confirmatorios solo cuando se ejecuten. |

## Figuras ya integradas

- Caja negra, proyección central, CDC, arquitectura funcional y organización del banco: esquemas explicativos de elaboración propia.
- Anexo C: flujos de identificación por pares y TRIAD de la revisión archivada, con rutas y commit de origen.
- Las capturas históricas de adquisición, evidencia de resultados piloto y captura de Vivado se conservan como tales. No se deben rotular como evidencia del DOE confirmatorio.
