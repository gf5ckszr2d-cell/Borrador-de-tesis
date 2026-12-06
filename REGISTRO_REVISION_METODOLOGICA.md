# Registro de cambios — revisión metodológica

- Base: `e64c400fadb6266553420a8852b0773d59909a10` (main).
- Capítulos 1–5: reorganización de contenido existente, requerimientos y matrices trazables.
- Valores de aceptación: se distinguen propuestas y criterios confirmados; los pilotos no son aceptación.
- DoE-01 actualizado por decisión del investigador: 216 solicitudes, 36 condiciones y seis rondas; sustituye las 180 de la v0.1. Los dos pilotos de 100 poses aleatorias emparejadas se mantienen como desarrollo.
- Distinción de validez interna y corrección externa, procesamiento e intervalo integral, evidencia de versiones distintas.
- Referencias: Padro (2012), Opromolla (2017), DS190, NASA SEH, documentación de ensayo del repositorio de implementación.
- Pendientes de la revisión inicial (actualizados en las secciones inferiores): calibración, regla angular individual, límites temporal y de disponibilidad, cobertura de restricciones, ejecución de DOE confirmatorio y aceptación.

- PDF: compilación remota reproducible con TeX Live, revisión visual de portada, índice, matrices y resultados; se compactan matrices y se mantiene el PDF actualizado en la rama de revisión.

## Fase 1 — línea base de requerimientos

- RD-01 aprobado: RMSE ≤ 1°; incertidumbre y cobertura por verificar.
- RD-02 (formulación histórica de Fase 1, sustituida en el cierre metodológico): ≥90% de determinaciones externamente comprobadas, 195/216. Se retiran alternativas 80% y 95%; la regla individual usa discrepancia angular + incertidumbre expandida ≤1° y correspondencias contrastadas.
- RD-03 y RD-03a: las cifras históricas 100 ms y 5 ms se examinan, sin adoptarlas como criterios vigentes. Cierre técnico indispensable: marcas de frontera, período efectivo y política de reintentos/timeout; presupuesto de ciclos de peor caso con límites de entrada y pausas. Solicitud detallada en Anexo D.
- RI-02 capacidad física, RI-03 conformidad temporal de implementación; no son KPI adicionales.
- Desarrollo de estructura 3.4 y anexos A–J; DOE confirmatorio de 216 solicitudes (36 × 6); pilotos no equivalen a aceptación. Anexos de evidencias y LAP en estructura para fase 2.
- Fuente técnica: commit 28888116abf03152111b331518ac2aabab67d391 de tesis-star-tracker, sin cambios a dicho repositorio.

- Refinamiento de fronteras temporales: RD-03a fija 10 ms (10 % de un período de referencia de 100 ms, asignación de diseño, 1 250 000 ciclos a 125 MHz). RD-03 conserva integridad y terminación acotada de la adquisición; la latencia integral y la adquisición se caracterizan sin otro umbral de desempeño. Los límites históricos de 5 y 100 ms y la propuesta de 500 ms no son criterios vigentes. Anexo D reserva evidencias de verificación, no datos para adaptar umbrales a los pilotos.

## Cierre metodológico — criterios definitivos

- K1: RMSE angular ≤1° sobre todas las estimaciones evaluables, incluidos errores superiores a 1°; evaluación de incertidumbre de la referencia.
- K2: ≥90 % de determinaciones válidas (195/216). Se sustituye la condición individual de discrepancia más incertidumbre ≤1° por verificación de integridad, asociación, condiciones internas justificadas y consistencia de correspondencias cuando sea contrastable. El RMSE y la disponibilidad se delimitan como indicadores independientes. No se cuentan falsas aceptaciones comprobadas; se registra cobertura de contraste externo.
- K3: procesamiento posterior a adquisición ≤10 ms. Se mantienen RD-03 y caracterización integral.
- Decisión de diseño de adquisición: intento inicial y como máximo un reintento, rechazo de cuadro incompleto, timeout y estado terminal inválido. Congelar los parámetros antes del DOE. Tarea técnica posterior: Codex deberá revisar/implementar la política en el RTL, verificar rutas normal, recuperación, agotamiento y timeout con simulación y evidencia, documentar señales y parámetros del bitstream. No se modificó el RTL en este cierre.
- Anexos H e I: DOE de 216 solicitudes y LAP actualizados; pilotos conservados como evidencia de desarrollo.

## Fase 2 — Capítulo 1

- Se refuerza la problemática desde la distribución funcional y los límites de integración, sin presumir ventajas universales de FPGA. Se delimita modo de identificación, dominio y objeto de estudio; se distingue latencia de procesamiento y restricciones de implementación. Se conserva la pregunta, los objetivos y los criterios de aceptación.
- Se incorporan antecedentes de von Wielligh et al. (cadena completa híbrida a 10 Hz, resumen publicado), Komarovskis (ESTCube-2, alcance parcial) y Haraguchi (banco HIL óptico). Se acota expresamente la brecha de integración y verificación, no de novedad universal.
- La comprobación técnica de asignación PL/PS se vincula a los Anexos B/D y al bitstream de aceptación; no se requieren simulaciones nuevas para la introducción.

## Fase 2 — Capítulo 2

- Se completan los fundamentos de marcos, rotaciones y cuaterniones, óptica y flujo digital de imágenes, segmentación, correspondencias e identificación, estimación TRIAD y verificación de desempeño. Los valores particulares se conservan en metodología.
- Se amplían lógica combinacional y secuencial, FSM, organización de memorias, latencia y aritmética de punto fijo; se incorporan fundamentos de CDC y figuras conceptuales de proyección y sincronización, con referencias técnicas UG473 y UG949. Se conservan todas las etiquetas de ecuaciones existentes.
- Se prepara una revisión visual automatizada de páginas seleccionadas en CI para suplir la indisponibilidad del entorno local.

## Fase 2 — Capítulo 3 y anexos técnicos

- Se consolida la selección cualitativa, matriz morfológica y alternativas de partición, plataforma, sensor y banco; se documentan capacidades DS190/DS180 y datos del fabricante del G5, sin puntuaciones ni comparación de prestaciones no ensayada.
- Se explicitan las cinco etapas en la organización de 3.5 y se incorporan esquemas funcionales de arquitectura y banco. Se ajusta la atribución del antecedente de 10 Hz a la cadena híbrida de von Wielligh, manteniendo RD-03a en 10 ms. Se conservan cálculos existentes y se explicitan las tolerancias internas sin convertirlas en criterios independientes de K1.
- Se completan matrices en Anexo A y contenidos de referencia B–G, preservando rutas y revisiones. Se incorporan dos diagramas existentes del repositorio técnico sin alterar RTL. Se amplían los procedimientos LAP del Anexo I y se conserva DOE H (216 solicitudes). Se actualiza FIGURAS_PENDIENTES.md con las evidencias solicitadas a Codex y su destino.

## Fase 2 — Desarrollo ampliado de la metodología (6 de diciembre de 2026)

- Se mantiene la investigación de factibilidad técnica y los capítulos 1, 2, 4 y 5 sin cambios de contenido. La Fig. 3.1 reproduce la Fig. 2.1-1, p. 6, de NASA/SP-2016-6105 Rev. 2, recortada del PDF oficial; se conserva el ciclo adaptado en una figura siguiente.
- Se introduce explícitamente la validación de los requerimientos antes de verificar su cumplimiento; cada ficha distingue necesidad, fuente, fundamento, formulación, criterio, método y evidencia. No se modifican valores K1–K3, DOE, LAP ni política de adquisición.
- Se desarrolla la propuesta de solución con la organización de cuatro dominios, alternativas justificadas narrativamente, contratos, dimensionamiento de memoria y ciclos, selección de sensor/plataforma, desarrollo de adquisición y localización y preparación del banco. Se usa como antecedente editorial el PDF del investigador «tesisiv2 (1).pdf», pp. 48–67 impresas, sin trasladar sus metas ni su perfil histórico.
- Se retira del capítulo 3 el objetivo y tratamiento de TRL 4 a petición del investigador. Recordatorio para revisión posterior: considerar una evaluación de madurez exclusivamente en discusión de resultados, separada del dictamen de factibilidad y con evidencia suficiente. El tratamiento ya existente del capítulo 4 no se amplía ni se reevalúa en esta intervención.
- La fuente de evidencia técnica continúa siendo el proyecto tesis-star-tracker. Los diagramas nuevos son conceptuales; no se declaran nuevas pruebas ejecutadas ni se modifica el RTL.

## Fase 2 — Sistematización del capítulo 3 y trazabilidad RTL

- Se explican RI (integración e implementación), RF (funcionales) y RD (desempeño y control temporal) en capítulo 1, manteniendo identificadores. Se sustituyen las fichas del capítulo 3 por dos cuadros complementarios: especificación y fundamento; criterios, método y evidencia. Se preservan K1–K3, DOE de 216 y reglas LAP; las precisiones de conteo e incertidumbre se mantienen en la sección de verificación.
- La propuesta describe directamente la arquitectura adoptada. El análisis comparativo y matriz morfológica se concentran en Anexo A, incluyendo la comparación de perfiles de imagen.
- Las cinco etapas incorporan esquema cuando aporta claridad, dimensionamiento, implementación RTL, algoritmo y diagrama de flujo. Se añade tabla de nomenclatura de adquisición, capacidades lógicas de registros y ROM y referencias a código VHDL de la revisión 28888116 en Anexo B, sin modificar el repositorio técnico.
- Se reemplaza la antigua imagen de máquina de estados por un esquema de adquisición basado en el RTL y política confirmatoria; se distingue el timeout pendiente de comprobación. Se incluyen fuentes al pie de figuras y algoritmos del capítulo 3.

## Fase 2 — revisión del lote 01 y fotografías del banco

- Se revisaron las dos capturas reales de Vivado aportadas por Codex. Se conservan como respaldo, sin insertarlas como prueba de la configuración confirmatoria, debido a la advertencia de referencias de módulos desactualizadas y a los cambios locales declarados en el manifiesto. Se cancela el esquemático general ilegible; no se pide volver a generarlo.
- Se limita la siguiente solicitud a los informes finales ya disponibles que acrediten RI-02/RI-03, cuando el investigador autorice la revisión de la configuración congelada. No hay lote activo.
- Se preparan dos figuras condicionales para fotos reales del banco y de cámara/FPGA, con inclusión automática de JPG o PNG y marcador explícito mientras no exista el archivo. Se traslada la foto histórica Nexys A7 al Anexo E, preservándola como antecedente.
