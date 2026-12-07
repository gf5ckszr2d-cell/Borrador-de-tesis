# Registro de revisión del borrador

## Estructura y decisiones editoriales

- Se tomó como base de numeración el PDF `C:/Users/alexa/Downloads/Borrador_de_tesis.pdf` y como referencia formal `C:/Users/alexa/Downloads/Plantilla_Borrador_de_tesis.pdf`. El PDF anterior tiene 19 secciones en metodología y 12 en resultados. Se conservaron esos encabezados y se agregaron subsecciones para ECSS, TRL, detalle técnico y evidencias recientes.
- La revisión editable de `C:/Users/alexa/Borrador-de-tesis` y la copia `Documentacion/tesis` alcanzaron seis capítulos. La edición entrega la organización de cinco capítulos solicitada. La sección 4.8 conserva su encabezado histórico y contiene subsecciones para la integración actual.
- Se reutilizó el estilo de portada y la configuración de papel del proyecto editable, con los datos de Ingeniería Mecatrónica. Se añadió la etiqueta de asesora y se consignó noviembre de 2026 como fecha de trabajo. Se mantuvieron frase y dedicatoria del PDF anterior y se reservaron las páginas de originalidad, agradecimientos, abstract y resumen. Para citas se empleó autor–año con `apalike` y BibTeX, como en el repositorio original. La plantilla consultada corresponde al ejemplo de Ingeniería Electrónica y de Telecomunicaciones. Confirmar en el formato final la denominación institucional, tildes de los nombres y fecha de portada.
- Se reformuló el problema hacia factibilidad técnica y se documentó la adaptación académica de ECSS. Se incorporaron anexos de verificación y prueba como referencia metodológica y la sección 5.3.4 de ECSS-E-HB-11A para TRL 4. El capítulo 5 contiene solo el encabezado.

## Evidencia de ingeniería y cambios de alcance

| Tema | Fuentes inspeccionadas y tratamiento |
|---|---|
| Arquitectura | El PDF temprano describe adquisición parcial en QQVGA y la documentación de octubre enumera variantes Nexys. La cadena evaluada corresponde a [Tesis_definitiva.xpr](../../Tesis_definitiva/Tesis_definitiva/Tesis_definitiva.xpr), con OV7670 QVGA, Arty Z7-10, PL a 125 MHz y asistencia de PS/PC para disparo, arranque y evidencia. La ruta operativa calcula hasta actitud en PL. |
| Generador | El perfil nominal de inicialización de 250 mm y 25° convive con el modo concentrado a 190 mm. La [revisión DoE-02](../Ensayos_G5/DoE_02/README.md) y el [código del patrón](../../Star_Tracker_FPGA/Star_Tracker_Oficial/Generadores/Generador_cielo_G5/patron_concentrado.js) respaldan la segunda configuración, con 48 fuentes sintéticas. Hipparcos queda como fundamento y antecedente. |
| Verificación digital | [Preparación de banco](../../Tesis_definitiva/Integracion_estelar/06_preparar_banco/README.md) para los 11 y 9 casos de identificación y TRIAD. [Simulación integrada](../../Tesis_definitiva/Integracion_estelar/07_latencia_xsim/README.md) para la vista central. [Repetibilidad por imagen](../../output/xsim_repetibilidad_g5/resumen.json) para las 25 reproducciones agrupadas en cinco imágenes. |
| Adquisición física | [Capturas de la variante de adquisición](../../tesis%20definitiva%20prueba%20Bitis/pruebas_fisicas/20261118T004408Z/INFORME.md) e [investigación del disparo por PC](../../Tesis_definitiva/Integracion_estelar/06_preparar_banco/disparo_pc/README.md). Un PASS de captura verifica su variante y su interfaz. |
| Utilización y temporización | [Utilización integral de referencia](../../Tesis_definitiva/Integracion_estelar/05_actitud_posruteo/utilizacion_ruteada.rpt) y [timing del candidato piloto](../../output/g5_mejora_lote100/timing.rpt). No se transfieren cifras de ocupación entre builds. El timing de +0,011 ns de setup se interpreta con las restricciones de ese informe. |
| Pilotos físicos | [Base](../Ensayos_G5/Datos/Lote_G5_100_20261126_180315.jsonl), [candidato](../Ensayos_G5/Datos/Lote_G5_100_20261126_183816_142016.jsonl), [resumen](../Ensayos_G5/DoE_02/resumen.json) y [foto 1 con su registro](../../output/Captura_G5_20261126_183826_322452/resultado.json). Se calcularon los estadísticos de intervalos a partir de los 100 registros del candidato. Los 84 cuaterniones válidos se contrastaron con la referencia nominal. |
| KPI y matriz | [Antecedente de asignaciones](../control/consulta_brayan_y_asignaciones.md), [DoE-01](../Ensayos_G5/Informes/DoE_01_y_tabla_KPI.md), [DoE-02](../Ensayos_G5/DoE_02/README.md) y [LAP](../Ensayos_G5/DoE_02/LAP.md). La propuesta más reciente cambia 180 por 216 peticiones. Se retuvieron los ID y umbrales provisionales de K1–K3. Los 100 ms desde solicitud y 0,1° RMS se presentan como metas históricas de diseño, pendientes de reconciliación. |

## Decisiones para revisión con la asesora

1. Aprobar requisitos críticos y umbrales antes del factorial. Definir si el 80 % se usará como umbral descriptivo del lote o como un piso inferencial con una regla de incertidumbre.
2. Precisar el estado de las metas históricas de 100 ms y 0,1° RMS. Los 5 ms post-BRAM y el RMSE frente a pose nominal son magnitudes de alcance diferente.
3. Confirmar perfil óptico, trazabilidad del bitstream, incertidumbre de la pose de referencia y criterios para faltantes de imagen o telemetría.
4. Completar los LAP confirmatorios y el expediente TRL después de ejecutar el factorial. El piloto deja evidencia de integración física para las poses ensayadas.


## Actualización del 6 de diciembre de 2026 — DOE final
- Se incorporaron las 216 mediciones de la revisión técnica c382ff60, con bitstream SHA-256 d1ee696aaa698d1e4bdace825e4df4852ae2823ecac127f8d475dd7c88da98af.
- Se actualizaron metodología, resultados, conclusiones, resumen, abstract y los anexos G–J. Se conservan los pilotos como históricos. Se documenta el anclaje interior según el informe técnico, no como inspección de una fuente RTL no publicada.
- Se mantienen los criterios de aceptación previamente fijados (1°, 90 %, 10 ms); el nuevo porcentaje 66,67 % dentro de 1° es descriptivo, no modifica K2. Se distingue conformidad numérica de aceptación formal.
- Quedan como evidencias de cierre los registros individuales de correspondencias, incertidumbre de referencia, respuesta ante fallo y los informes de implementación del mismo bitstream. Las 100 tomas aleatorias adicionales son opcionales y se analizarán por separado si se realizan.

- Se desarrolló el tamaño del factorial y la caracterización de precisión de una muestra complementaria de 100 orientaciones aleatorias con referencia al manual estadístico NIST/SEMATECH; no se presenta como cálculo previo a la elección del investigador.


## Validación complementaria de 100 poses — 6 de diciembre de 2026
- Se incorporó la campaña técnica acce6404 (100 solicitudes, 99 banderas válidas, RMSE nominal 0,839524° en 99 estimaciones, máximo post-BRAM 4,5594 ms), con el mismo BIT del DOE y la versión 22 de escena.
- Se agregó la comparación por campaña, las capturas P001 y P052, el análisis del único rechazo, la semilla, los rangos de poses y el intervalo descriptivo de Wilson bajo hipótesis de independencia.
- Se actualizaron resumen, abstract, conclusiones, matrices, referencias y Anexo J. Se preserva el DOE de 216 como campaña principal y no se cambian criterios. No se atribuye validación externa ni cierre integral donde falta evidencia.

## Presentación de resultados físicos y digitales

Se retiró la comparación visual entre el estímulo simulado y la fotografía del piloto. P001 y P052 sustentan la interpretación de detecciones, asociaciones y rechazo. Se reservaron inclusiones condicionales para tres capturas verificables en fondo blanco.

## Revisión editorial de resultados
- Capítulo 4: presenta el perfil ensayado, estímulos de los bancos, criterios observables, salidas verificables, conteos de las 216 solicitudes, resultados P001/P052, tiempos y tablas de la construcción final. Los casos XSim archivados se distinguen de las campañas físicas.
- Se incorporaron los resultados de los logs de agrupamiento, identificación (11 casos) y actitud (9 casos), sin atribuir a la revisión final pruebas de desarrollo. Los seis espacios gráficos se vinculan al encargo local de Codex.
- Se sustituyó la tabla principal de recursos por la utilización colocada de la construcción del BIT ensayado, se incorporó una tabla de temporización y se actualizó la matriz de cumplimiento. Los informes recuperados se citan por commit; la cobertura de interfaces y los contrastes pendientes conservan su estado.
- Se redistribuyeron las tablas, figuras y resultados de los pilotos anteriores y de implementación de referencia a los anexos J y F, conservando sus etiquetas utilizadas desde metodología.
