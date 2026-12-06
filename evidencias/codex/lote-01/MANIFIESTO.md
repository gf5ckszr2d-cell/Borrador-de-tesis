# Lote 01 — Evidencias de Vivado

Fecha: 2026-12-06. Tesis: 609ccb5. Implementación: HEAD 14affd115fada4a8eff4a8a25de13648bf93fa64 con cambios locales sin confirmar en RTL y otros archivos. No se atribuye la copia al commit técnico de referencia 28888116.

Proyecto abierto: Tesis_definitiva/Tesis_definitiva/Tesis_definitiva.xpr. Vivado 2025.2. Top elaborado design_1_wrapper. Dispositivo xc7z010clg400-1, placa Arty Z7-10. Vivado advierte que hay referencias de módulos desactualizadas. La correspondencia entre dichas referencias y las fuentes locales requiere revisión. Las vistas no acreditan el estado del bitstream ni la aceptación del diseño.

| ID | Estado | Archivo y vista | Alcance y limitaciones | Destino |
|---|---|---|---|---|
| C01-01 | Obtenida | 01_diseno_bloques_ps_pl.png, Block Design design_1 | Muestra processing_system7, top_star_tracker, señales de cámara, reloj y disparo y observador. Captura recortada de la interfaz. Las líneas no establecen por sí solas la asignación funcional. | 3.4.5 y RI-01 |
| C01-02 | Obtenida | 02_jerarquia_rtl.png, Netlist del diseño elaborado | Muestra wrapper, design_1, top_star_tracker, sistema, cámara, centroides, identificador y actitud. Algunos nombres de entidades se truncan por el ancho del panel. Captura recortada de la interfaz. | 3.6 y Anexo B |
| C01-03 | Pendiente | 03_esquema_adquisicion_bram.png | El schematic obtenido al abrir la selección mostró 15636 celdas y 16702 redes, sin legibilidad suficiente para distinguir captura_y, guardar_imagen y BRAM ni sus conexiones. No se guarda como evidencia. | 3.5.1 y Anexo D |

Se abrió el diseño elaborado, operación que Vivado ejecutó como synth_design -rtl para análisis RTL. No se lanzó una corrida de síntesis ni implementación, no se programó la placa ni se realizaron ensayos físicos. Las capturas son vistas de configuración, no demuestran cumplimiento ni son evidencia confirmatoria del DOE.
