# Evidencia de cierre

Fecha de recuperación: 6 de diciembre de 2026. Campaña final: commit técnico c382ff604ac11de418d9bc86e3cf58b9919049ab. El archivo local output/g5_anclaje_interior/tesis_definitiva.bit tiene SHA-256 d1ee696aaa698d1e4bdace825e4df4852ae2823ecac127f8d475dd7c88da98af, coincidente con los metadatos de la campaña. La carpeta local conserva bitstream.json y consola.log de la construcción; se incluyen los informes originales de esa carpeta y de su proyecto impl_1. El informe de utilización corresponde al estado colocado, no a un nuevo informe posruteo.

- timing.rpt: resumen postroute physopt de design_1_wrapper, xc7z010clg400-1, Vivado 2025.2, WNS +0,022 ns y WHS +0,035 ns. Contiene puertos sin retardos completos; no se afirma cobertura total.
- rutas.rpt: 23267 redes ruteables completamente conectadas y cero errores de ruteo.
- drc.rpt: 126 advertencias, incluyendo 125 sobre pipeline DSP y una red sin cargas ruteables.
- design_1_wrapper_utilization_placed.rpt: informe de colocación del proyecto de la misma carpeta y corrida impl_1. 11281 LUT, 14494 registros, 29,5 BRAM y 50 DSP.
- bitstream.json: huella, reloj y márgenes reportados por el proceso de construcción.
- figuras/p001_centroides_asociaciones.png: superposición generada por generar_p001.py a partir de foto.png y resultado.json de P001, commit acce64042f7b47f9852628a81373965b85fdcfe9. Son nueve centroides y ocho asociaciones registradas; el índice 0 no tiene ID. La imagen se amplió por vecino más próximo para legibilidad.
- Las fotografías locales denominadas Montaje_final.png muestran una Nexys A7; no acreditan el montaje final Arty y G5.
- Las capturas Vivado de la sesión anterior muestran referencias desactualizadas y no acreditan correspondencia con este BIT. Falta obtener las vistas solicitadas del proyecto de la corrida final y una traza XSim representativa.
- La existencia del registro agregado corridas.jsonl no acredita por sí sola la disponibilidad de todas las tramas originales y el contraste externo de correspondencias. La incertidumbre de referencia geométrica y las pruebas de ausencia de VSYNC y cuadro incompleto requieren evidencia específica.
