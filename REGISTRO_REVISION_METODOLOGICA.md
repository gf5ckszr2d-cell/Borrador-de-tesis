# Registro de cambios — revisión metodológica

- Base: `e64c400fadb6266553420a8852b0773d59909a10` (main).
- Capítulos 1–5: reorganización de contenido existente, requerimientos y matrices trazables.
- Valores de aceptación: se distinguen propuestas y criterios confirmados; los pilotos no son aceptación.
- DoE-01 actualizado por decisión del investigador: 216 solicitudes, 36 condiciones y seis rondas; sustituye las 180 de la v0.1. Los dos pilotos de 100 poses aleatorias emparejadas se mantienen como desarrollo.
- Distinción de validez interna y corrección externa, procesamiento e intervalo integral, evidencia de versiones distintas.
- Referencias: Padro (2012), Opromolla (2017), DS190, NASA SEH, documentación de ensayo del repositorio de implementación.
- Pendiente: calibración, regla angular individual, límites temporal y de disponibilidad, cobertura de restricciones, ejecución de DOE confirmatorio y aceptación.

- PDF: compilación remota reproducible con TeX Live, revisión visual de portada, índice, matrices y resultados; se compactan matrices y se mantiene el PDF actualizado en la rama de revisión.

## Fase 1 — línea base de requerimientos

- RD-01 aprobado: RMSE ≤ 1°; incertidumbre y cobertura por verificar.
- RD-02 aprobado: ≥90% de determinaciones externamente comprobadas, 195/216. Se retiran alternativas 80% y 95%; la regla individual usa discrepancia angular + incertidumbre expandida ≤1° y correspondencias contrastadas.
- RD-03 y RD-03a: las cifras históricas 100 ms y 5 ms se examinan, sin adoptarlas como criterios vigentes. Cierre técnico indispensable: marcas de frontera, período efectivo y política de reintentos/timeout; presupuesto de ciclos de peor caso con límites de entrada y pausas. Solicitud detallada en Anexo D.
- RI-02 capacidad física, RI-03 conformidad temporal de implementación; no son KPI adicionales.
- Desarrollo de estructura 3.4 y anexos A–J; DOE confirmatorio de 216 solicitudes (36 × 6); pilotos no equivalen a aceptación. Anexos de evidencias y LAP en estructura para fase 2.
- Fuente técnica: commit 28888116abf03152111b331518ac2aabab67d391 de tesis-star-tracker, sin cambios a dicho repositorio.

- Refinamiento de fronteras temporales: RD-03a fija 10 ms (10 % de un período de referencia de 100 ms, asignación de diseño, 1 250 000 ciclos a 125 MHz). RD-03 conserva integridad y terminación acotada de la adquisición; la latencia integral y la adquisición se caracterizan sin otro umbral de desempeño. Los límites históricos de 5 y 100 ms y la propuesta de 500 ms no son criterios vigentes. Anexo D reserva evidencias de verificación, no datos para adaptar umbrales a los pilotos.
