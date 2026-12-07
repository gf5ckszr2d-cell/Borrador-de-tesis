# Encargo de Codex: cierre de evidencias del capítulo 4

**Prioridad actual (Work):** sincronizar `Borrador-de-tesis` en `revision-metodologia-requerimientos`, revisar los apartados 4.2 y 4.5 ya desarrollados por Work y sustituir los espacios gráficos por evidencias reales. El capítulo 3 queda para una revisión posterior. Las fotografías reales del montaje las incorporará el investigador; no buscarlas ni generar sustitutos.

Ya están incorporados los resultados físicos del DOE de 216 solicitudes, la campaña de 100 orientaciones, el detalle P001/P052, los logs archivados de agrupamiento, identificación (11 casos) y TRIAD (9), los informes originales del BIT ensayado, la tabla de recursos colocados, la matriz actualizada y la gráfica de latencia. No repetir campañas, no reescribir los capítulos 1–3, no modificar RTL ni generar otro bitstream. El BIT ensayado es `output/g5_anclaje_interior/tesis_definitiva.bit`, SHA-256 `d1ee696aaa698d1e4bdace825e4df4852ae2823ecac127f8d475dd7c88da98af`.

## 1. Recuperar seis evidencias visuales concretas

Abrir Vivado/XSim local con la configuración disponible que corresponda a la prueba. Priorizar registros y archivos WDB de las pruebas ya ejecutadas. Si falta una traza indispensable, ejecutar el testbench existente de forma acotada, con la revisión identificada y sin cambios de RTL. Exportar PNG de fondo blanco nativo, señales oscuras y legibles, escalas, nombres y cursores. Las figuras se insertan automáticamente al colocar el PNG en el nombre exacto. No simular una captura de pantalla con IA.

| Ruta en la tesis | Abrir y registrar | Qué debe verse |
|---|---|---|
| `figuras/xsim_sccb_escritura.png` | `tb_i2c_master.vhd` en `Tesis_definitiva/Tesis_definitiva/Tesis_definitiva.srcs/sim_1/new/` | SCL, SDA, START, bytes 42/12/80 hex, ACK de cada byte, STOP, done/ack_error; medir duración de nivel alto de SCL y guardar log. |
| `figuras/xsim_init_xclk.png` | `tb_ov7670_init_config.vhd` y `tb_ov7670_xclk_gen.vhd` del mismo directorio | Dos vistas recortadas con escalas propias: start, busy, paso, registro, dato, done/error en la inicialización; reset, locked, XCLK y período medido con cursores. Guardar logs con resultado real de 26 pares, espera de reset y prueba NACK si los bancos coinciden. |
| `figuras/xsim_bram_resultados.png` | `tb_captura_y.vhd` y traza integrada QVGA/BRAM existente | PCLK, VSYNC, HREF, byte de luminancia, enable/dirección de escritura, fin de cuadro y frame_ready. Mostrar el inicio y cierre mediante vistas con escala si necesario. Guardar conteo de 76 800 bytes y resultado del cotejo del estímulo. |
| `figuras/vivado_zynq_disparo.png` | Diseño de bloques de la corrida ensayada | Conexión PS Zynq y disparo a adquisición. Encuadrar únicamente esa ruta, excluir el observador de depuración sin editar el diseño. |
| `figuras/vivado_entrada_qvga.png` | RTL elaborado o esquema acotado del bloque de entrada | PCLK, VSYNC, HREF y D[7:0] conectados a captura. Evitar el esquema general de miles de celdas. |
| `figuras/vivado_timing_final.png` | Timing Summary de la corrida `output/g5_anclaje_interior` (informe ya recuperado) | WNS +0,022 ns, WHS +0,035 ns, cero extremos fallidos de setup/hold y, si se puede incluir legiblemente, identificación de la corrida. |

Guardar las trazas auténticas (o sus enlaces versionados), logs y un manifiesto en `evidencias/codex/cierre/`. Si se reutiliza una prueba archivada, identificar su versión. Una captura con referencias desactualizadas no acredita la configuración final. Si una prueba no está disponible o falla, registrar el resultado real y su alcance. No cambiar criterios ni eliminar las evidencias históricas.

## 2. Completar la sección 4.2 con los resultados obtenidos

- En 4.2.1 consignar los bytes realmente observados, número de ACK, duración de SCL, resultado y log. La tabla existente describe los valores esperados del testbench; añadir observados y dictamen solo tras comprobar.
- En 4.2.2 documentar número de pares realmente enviados, duración de la espera de reset, resultado normal/NACK y duración de la inicialización si se midió directamente.
- En 4.2.3 documentar período y ancho alto XCLK medidos y comportamiento de LOCKED/reset; distinguir PCLK modelado del físico.
- En 4.2.4–4.2.5 registrar conteo de muestras, cotejo digital y evidencia de rechazo del cuadro incompleto. El banco de referencia `pruebas_arty_z7/captura_ov7670_qvga/tb/tb_store_integrity.vhd` define cuadro completo, corto, inválido y duplicado. Los resultados deben vincularse al log y a la revisión; la ausencia de VSYNC y la política de timeout/recaptura corresponden a la aceptación RD-03.
- En 4.2.6 preservar la explicación de STY1/ STC1/ STM1/ STQ3. Si existen tramas originales de una solicitud final, adjuntar un extracto decodificado con cabecera, longitud, checksum y asociación por ID (usar P001 si es posible); no generar capturas para cada trama.
- En 4.2, apartado de preprocesamiento y centroides, localizar los registros de `pruebas_arty_z7/centroides/pc/validar_centroides.py` y las pruebas de calibración de centroides reales. Añadir tabla breve con referencia, coordenadas medidas y discrepancia en píxeles si hay referencia independiente; si existe una comparación de imagen/umbral legible, usar una única figura. Diferenciar máscara simulada y detecciones registradas. La figura P001 ya está incluida; no recrearla.
- Conservar los casos de identificación y actitud ya incorporados por Work. Si hay un resultado archivado más específico del RTL definitivo, añadir únicamente el contraste correspondiente, con procedencia.

## 3. Cerrar las comprobaciones imprescindibles de aceptación con registros existentes

| Requerimiento | Evidencia que falta localizar o comprobar |
|---|---|
| RI-01 | Fuentes RTL efectivas y asignación de las cinco etapas al BIT ensayado; identificar catálogo, paquetes ópticos y anclaje. |
| RD-01 / LAP-01 | Datos reales de calibración, geometría, resoluciones de instrumentos y contraste de referencia que permitan evaluar incertidumbre. |
| RD-02 / LAP-02 | Registros originales de las 216 solicitudes; integridad y contraste de las asociaciones cuando sea posible. Mantener el mínimo de 195 de 216. |
| RD-03 / LAP-03 | Parámetros efectivos de intentos/timeout y pruebas de terminación ante cuadro incompleto/ausencia de VSYNC; P052 corresponde a rechazo de identificación. Si falta una prueba adicional física, informar el impedimento. |
| RD-03a / LAP-03 | Confirmar inicio post-BRAM, estado terminal, reloj 125 MHz y conversión de ciclos; máximo observado, sin afirmar una cota garantizada. |
| RI-02 / RI-03 | Los informes de utilización colocada, timing, DRC y ruteo de la corrida identificada ya están incorporados. Revisar 3 entradas y 5 salidas sin retardo, 11 entradas parciales, excepciones XDC y CDC de la misma construcción. No repetir síntesis/ruteo. |

Mantener la definición operativa de factibilidad y los criterios K1 RMSE ≤ 1°, K2 ≥ 90 % y K3 ≤ 10 ms. Actualizar la matriz y el Anexo E/F/I solo con resultados comprobados. Si no se recupera una evidencia, dejar el estado correspondiente sin afirmar que se ejecutó.

## 4. Entrega

Primero ejecutar el lote de capturas e integrar los logs y observaciones en 4.2/4.5. Luego completar los contrastes de aceptación que puedan resolverse con la evidencia existente. Compilar el PDF, comprobar que se insertan imágenes, revisar referencias y maquetación, registrar cambios y hacer commit/push a la misma rama. Las figuras de adquisición en resultados y metodología tienen rutas distintas para evitar una inserción automática duplicada. Al revisar posteriormente el capítulo 3, podrá remitirse a la evidencia de 4.2. 

No crear informes paralelos ni extender la narración de cambios de diseño. Los dos pilotos históricos y los informes previos están en los anexos F y J. El cuerpo principal presenta el prototipo y las campañas de aceptación.

Fuentes: [DOE 216](https://github.com/gf5ckszr2d-cell/tesis-star-tracker/tree/c382ff604ac11de418d9bc86e3cf58b9919049ab/Documentacion/Ensayos_G5/DoE_02/Resultado_final), [100 orientaciones](https://github.com/gf5ckszr2d-cell/tesis-star-tracker/tree/acce64042f7b47f9852628a81373965b85fdcfe9/Documentacion/Ensayos_G5/Piloto_aleatorio_100), [manifiesto de cierre](evidencias/codex/cierre/MANIFIESTO.md). El lote 01 permanece archivado.
