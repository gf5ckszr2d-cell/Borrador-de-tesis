# Figuras pendientes

Las etiquetas corresponden a las llamadas de `\figurapendiente`. El número se actualiza al compilar. Las fuentes se indican con rutas desde la raíz del repositorio.

| Ubicación | Etiqueta | Contenido y función | Procedencia |
|---|---|---|---|
| 2.1, marcos | `fig:marcos` | Ejes de cámara, monitor y patrón, eje óptico, transformación cámara a referencia y sentidos de giro. Permite leer correctamente la convención del cuaternión. | Elaboración propia. `Star_Tracker_FPGA/Star_Tracker_Oficial/Generadores/Generador_cielo_G5/patron_rotacion.js` |
| 3.1, ECSS | `fig:ecss` | Secuencia requisito, diseño, implementación, verificación por bloque, integración y banco. Mostrar productos y realimentación ante incidencias. | Elaboración propia. ECSS-M-ST-10C Rev.1, ECSS-E-ST-10C Rev.1 y ECSS-E-ST-10-02C Rev.1 |
| 3.1, TRL | `fig:trl` | Vincular definición del elemento, requisitos, montaje, plan y resultados. Señalar evidencias piloto y confirmatorias. | Elaboración propia. ECSS-E-HB-11A, 5.3.4 |
| 3.3, arquitectura | `fig:integral` | Cámara, PL, PS y PC, con las cinco etapas, BRAM, lista, ROM, señales de control y salida del cuaternión. Mostrar la frontera del procesamiento. | Elaboración propia. `Tesis_definitiva/Tesis_definitiva/Tesis_definitiva.xpr` y `Tesis_definitiva/Integracion_estelar/06_preparar_banco/diagramas/` |
| 3.5, adquisición | `fig:timing` | Captura o esquema de SCCB, bloqueo XCLK, PCLK, VSYNC, HREF, datos Y/crominancia, escritura y cuadro disponible. Marcar el dominio de cada señal. | Elaboración propia con evidencia XSim. `Tesis_definitiva/Integracion_estelar/07_latencia_xsim/resultado_reloj_modelado/hitos.vcd` |
| 3.6, preprocesamiento | `fig:memoria` | Direcciones por filas, puertos y relojes de BRAM, latencia de lectura y propiedad del cuadro. Mostrar por qué se puede repetir la lectura. | Elaboración propia. `bram_imagen.vhd` y `top_captura_centroide.vhd` en el XPR |
| 3.7–3.8, detector | `fig:detector` | Vecindad de ocho, etiquetas y fusiones, estados de recorrido, momentos, división, lista y desborde. Explica qué valida cada prueba. | Elaboración propia. `agrupar_pixeles.vhd`, `deteccion_centroides.vhd` y `calcular_centroides.vhd` |
| 3.9, banco | `fig:banco` | Fotografía del montaje con referencias de distancia, soporte, monitor, cámara y enlace a la PC. Acompañar con croquis de intersección con el cilindro y desplazamiento de presentación. | Fotografía del montaje de ensayo por seleccionar y esquema propio basado en `Documentacion/Geometria_patron/` |
| 3.11, identificación | `fig:id` | Flujo del par ancla, cubetas vecinas, órdenes, control de consistencia y selección. Mostrar tabla y lista de asociaciones. | Elaboración propia. `Tesis_definitiva/Integracion_estelar/06_preparar_banco/diagramas/identificacion/` |
| 3.12, TRIAD | `fig:triad` | Bases de referencia y cámara, productos cruzados, rotación, escalado, normalización y verificación de residuo. | Elaboración propia. `Tesis_definitiva/Integracion_estelar/06_preparar_banco/diagramas/actitud/` |
| 4.8, implementación | `fig:vivado` | Timing Summary y estado de ruteo del candidato. Identificar build, reloj, WNS/WHS y puertos sin retardos especificados. | Evidencia. `output/g5_mejora_lote100/timing.rpt`, `rutas.rpt` y `drc.rpt` |
| 4.9, validación | `fig:actitud` | Panel o lámina que compare pose y cuaternión nominales con cuaternión de PL, asociaciones, error y estado en una sola toma. Incluir ID de corrida y referenciar registro original. | Evidencia. `output/Captura_G5_20261126_183826_322452/resultado.json` y `foto.png`. Para aceptación, sustituir por toma identificada del factorial |
| 4.9, indicadores | `fig:kpi` | Error por pose solo en salidas evaluables, validez por todas las solicitudes y latencias por etapa. Incluir cobertura y serie confirmatoria cuando exista. | Elaboración propia. `Documentacion/Ensayos_G5/DoE_02/resumen.json` y lotes en `Datos/` |

La figura comparativa de estímulo XSim y captura física ya integra dos archivos originales. Su etiqueta es `fig:capturas`. Las imágenes corresponden a entradas diferentes.
