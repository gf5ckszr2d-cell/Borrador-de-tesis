# Encargos técnicos de Work para Codex — ejecución mínima

Rama de tesis: `revision-metodologia-requerimientos`. Implementación: `gf5ckszr2d-cell/tesis-star-tracker`.

## Estado actual: sin lote activo

**No ejecutar más capturas ni realizar síntesis, simulaciones o cambios del diseño por iniciativa propia.** El investigador prioriza terminar el documento y evitar gasto de tokens. Solo se abrirá un lote cuando una evidencia sea indispensable y el investigador lo indique.

## Lote 01 — cerrado tras revisión de Work (2026-12-06)

| Evidencia | Decisión |
|---|---|
| C01-01 Diseño de bloques PS/PL | Conservar como respaldo de integración. No insertar como evidencia final: la vista advierte referencias de módulos desactualizadas y la revisión local contiene cambios sin confirmar; existe una captura histórica en la tesis. |
| C01-02 Jerarquía RTL elaborada | Conservar como respaldo de jerarquía. No repetir ni insertar como prueba de conformidad de un bitstream. La lista de archivos y esquema funcional de la tesis ya explican la cadena. |
| C01-03 Esquemático general de adquisición/BRAM | **Cancelado.** La vista de 15 636 celdas y 16 702 redes no es legible; no aporta más que el diagrama funcional y la descripción RTL existentes. No invertir más tiempo en recuperarlo. |

Los originales y las limitaciones permanecen en [evidencias/codex/lote-01](evidencias/codex/lote-01/MANIFIESTO.md). No se atribuyen al commit técnico 28888116 ni al bitstream confirmatorio.

## Siguiente evidencia técnica indispensable — en espera de autorización y configuración final

Si el investigador confirma que la implementación de aceptación está congelada y pide ejecutar el siguiente encargo, recuperar **solo los informes finales de Vivado que ya existan** del mismo dispositivo, proyecto y bitstream:

- Informe de utilización de recursos, para RI-02.
- Informe de Timing Summary (WNS, WHS y caminos fallidos), y DRC/estado de ruteo si están disponibles, para RI-03.

Entregar los archivos originales y un resumen breve de la revisión, identificación de la corrida y correspondencia con el bitstream. Una captura del resumen de implementación es opcional, únicamente si es legible y complementa los informes; no producir capturas de esquemáticos ni ejecutar una nueva corrida para generar una imagen. Si no existe evidencia de la configuración final, informar el impedimento y detenerse. No editar el RTL ni el documento. No presentar resultados de una revisión anterior como finales.

## Fotografías reales del investigador

Las siguientes imágenes no son un encargo a Codex. El investigador las coloca en [figuras/fotos_reales](figuras/fotos_reales/README.md) y LaTeX las incorpora al recompilar automáticamente, sustituyendo el espacio reservado:

- Vista general del banco G5.
- Detalle de la OV7670, soporte y Arty Z7-10.

El inventario [FIGURAS_PENDIENTES.md](FIGURAS_PENDIENTES.md) solo conserva posibles evidencias futuras; no constituye una lista a ejecutar. No generar fotografías artificiales o imágenes representativas de hardware inexistente.
