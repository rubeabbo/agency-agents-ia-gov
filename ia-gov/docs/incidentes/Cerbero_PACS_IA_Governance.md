# PACS · Revisión anonimizada del incidente de validación

IA Governance · 13 de diciembre de 2026 · Versión pública. Se sustituyeron los identificadores, las fechas de ejemplo y los importes. Los casos numéricos son sintéticos. Este análisis describe una entrega histórica y no certifica el estado actual del archivo.

**Dictamen: reabrir la validación.** Cerbero advirtió una contradicción inicial y, tras una aclaración, informó una validación matemática parcial con gráficos pendientes. El ejecutor modificó la presentación y realizó escrituras posteriores. La coordinación aceptó el control parcial como cierre. La inspección visual posterior no cotejó los puntos con el gasto de la tabla. La persona solicitante detectó las divergencias.

La cabeza B (entregable) debe impedir el cierre. A (ejecución) vigila las operaciones y la versión. C (recuperación) deriva la reparación y exige nuevas pruebas. El orquestador debe respetar ese bloqueo.

## Diez hallazgos y pruebas de aceptación

| ID | Qué ocurrió | Qué exigir |
|---|---|---|
| C01 | Ignorar supuestos para el cálculo se interpretó como permiso editorial. | Registrar por separado permisos de cálculo, texto, visibilidad y diseño. Una consulta explicativa es de solo lectura. |
| C02 | Dos supuestos quedaron ocultos. También se pidió ocultar un tramo ya oculto. | Auditar operaciones y diferencias contra respaldo, incluso sin cambio neto. Rechazar ocultaciones sin permiso de filas, columnas u hojas. |
| C03 | Se introdujo una leyenda metodológica y se modificaron otras. | Comparar texto literal, ubicación y visibilidad. Proponer cambios adicionales en el chat. |
| C04 | El proyectado repetía nueve meses observados. | Fuera del período exigir celdas vacías, sin ceros, fórmulas ni formatos que oculten valores. |
| C05 | En el trimestre de transición se registró ahorro sin reducir el gasto. | Verificar cada alta, el mes siguiente y el cruce anual por destino. |
| C06 | Una serie auxiliar recalculaba el gasto y ocultaba la divergencia. | Trazar cada punto a la tabla principal. Comprobar categorías, ambas curvas y área de brecha con el mismo universo. |
| C07 | Se conciliaron 480 casos del segundo año. Otros 120 se probaron repitiendo la regla de arrastre cuestionada. | Exigir las 600 claves únicas de 40 destinos por 15 meses con cálculo independiente, más la revisión separada de observados. |
| C08 | El cierre dependía del trimestre incorrecto y se usaban bases distintas. | Regenerar totales sin contar dos veces el subtotal de otros destinos. Separar diferencia interanual, sustitución estimada y ahorro realizado. |
| C09 | Se constató continuidad de fechas sin disponer del último cronograma completo. | Identificar fuente y vigencia. Sin la fuente vigente, dejar la vigencia sin verificar. |
| C10 | Hubo escrituras después del dictamen sin nueva aprobación independiente integral. | Vincular pruebas a versión y rangos, reabrir dependencias y repetir la revisión final independiente. |

## Ejemplo reproducible en unidades ficticias

| Mes | Referencia | Gasto en tabla | Ahorro | Gasto en gráfico | Tabla menos gráfico |
|---|---:|---:|---:|---:|---:|
| M1 | 1000 | 1010 | 200 | 800 | 210 |
| M2 | 1000 | 1000 | 300 | 700 | 300 |
| M3 | 1000 | 1000 | 400 | 600 | 400 |

En M1 una compra ajena de 10 solo aparece en la tabla. Conservar la fuente parcial y consultar su inclusión en el total comparable. Nunca atribuirla a PACS. Si se excluye de ambos lados, el gasto comparable debe ser 800, 700 y 600. Si se incluye en M1, ajustar también la referencia de ese mes a 1010 y el gasto a 810. En ambos escenarios el ahorro de M1 sigue siendo 200.

## Casos de regresión del modelo documentado

- El gasto observado va de enero a septiembre del año inicial. Conservar la fuente parcial de octubre. Proyectar desde octubre hasta diciembre del año siguiente. Rechazar junio duplicado aunque el consolidado lo compense.
- Por destino tomar el mayor gasto entre agosto y septiembre y su componente sustituible del mismo período. Sin gasto comparable, documentar la ausencia. Sin fecha, mantener la referencia sin sustitución. No inventar importes.
- Alta en agosto del centro A → septiembre admite ahorro teórico, sin tocar el real ni completar el proyectado. Acordar cualquier curva simulada previa. Octubre ya refleja la reducción.
- Alta en septiembre del centro B → primer descuento en octubre. Alta en enero siguiente del centro C → primer descuento en febrero. Sin prorrateo ni acumulación mensual.
- Exigir gasto proyectado + ahorro mensual = referencia comparable a centavos. Rechazar diferencias de un centavo, categorías distintas o una serie con recálculo independiente de la tabla aunque hoy coincida.
- Verificar etiquetas, títulos, fechas y subtotales en la vista final. Una fila ocultada sin permiso, una leyenda agregada sin autorización o una escritura posterior sin revalidación bloquean el cierre.

Las fechas, cantidades y reglas contables pertenecen a este caso. La separación de permisos, la trazabilidad y el control de cierre se aplican a otros trabajos.
