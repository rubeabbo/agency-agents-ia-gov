# EXECUTIVE DESIGN STUDIO: catálogo y coordinación

Esta división independiente contiene la entrada `eds` y ocho especialistas con IDs estables. Arquitecto coordina en la sesión principal; Cerbero audita. La marca del estudio no se agrega a documentos de clientes salvo pedido.

El repositorio **agency-agents-ia-gov** es canónico para perfiles, registro de división y conversión. El repositorio [IA-GOV, referencia inmutable](https://github.com/rubeabbo/IA-GOV/tree/26d500a1dd5050d426162bfb9480f81bc1469f5c/integrations/executive-design-studio) es canónico para el runtime, motor, memoria privada y contratos de operación. La integración usa **contrato 1.0.0** y fija su dependencia en `source-ref.json`; cada despliegue registra los commits exactos de ambos repositorios en su manifiesto. No se duplican motores ni corpus entre repositorios. Las ramas y PR pendientes no implican incorporación en main.

## Instalación local verificable

Desde este checkout, con Python 3.11 o posterior:

```text
python scripts/eds-catalog.py validate
python scripts/eds-catalog.py install --catalog /ruta/al/catalogo --codex-home /ruta/a/.codex
python scripts/eds-catalog.py install --catalog /ruta/al/catalogo --codex-home /ruta/a/.codex --apply
```

Sin `--apply`, se muestra un diagnóstico sin cambios. Si se omite `--catalog`, se lee el estado `userClone` de Agency Agents; no se sustituye su fuente ni se escribe su índice. `--codex-home` respeta `CODEX_HOME`. El instalador preserva instrucciones ajenas, todos los perfiles ajenos a EDS, los especialistas locales adicionales dentro de EDS y cualquier división adicional. Sólo actualiza los nueve IDs de esta división y su pauta de convocatoria. Produce respaldo fechado con originales, hashes y reversión selectiva; una segunda aplicación idéntica debe registrar cero cambios.

El runtime se instala por su instalador canónico de IA-GOV, no por el script del catálogo. Este script no incluye documentos, IDs de Drive, rutas personales ni configuración de acceso.

Para la conversión general del catálogo:

```bash
bash scripts/convert.sh --tool codex
bash scripts/install.sh --tool codex --division executive-design-studio --dry-run
```

El campo opcional `id` conserva el identificador aunque cambie el nombre humano. Los perfiles sin ese campo mantienen su comportamiento anterior. La conversión Codex usa `id` como nombre del runtime cuando existe; las descripciones y el cuerpo se conservan.

## Operación colectiva

«EDS» o «Executive Design Studio» junto a un encargo activa la misma convocatoria, sin distinguir mayúsculas y sin exigir `@`. La mera aparición del nombre en un documento no dispara producción. Arquitecto decide equipo y dependencias sin pedir al usuario que seleccione especialistas. «Equipo completo» exige ocho contribuciones reales, con tandas si hay límites de concurrencia. Una corrección literal de título necesita Producción y verificación localizada.

Antes de producir, el agente consulta novedades y estados de MEREVA con conectores autorizados. Lee las pestañas y permisos reales; no cambia permisos. Entrega un snapshot privado al comando `sync` y recupera antecedentes mediante `start`. El agente prepara los datos internos; no se pide al usuario JSON ni estilos. Si Drive no responde, queda una cola local pendiente y se continúa con fuentes accesibles, sin simular sincronización. No hay proceso residente ni suscripción: el control corre al iniciar cada encargo o ante una orden explícita de aprendizaje.

«EDS, aprendé de esta presentación» procesa el adjunto, ruta o enlace autorizado con la misma ingesta. Un archivo usado sólo temporalmente no entra a memoria duradera. Se aceptan lotes y formatos soportados por el runtime; el resto se informa sin bloquear los compatibles.

## Contrato operativo 1.0.0

Los siguientes comandos corresponden al runtime canónico. `--db` va antes del subcomando; los paths son ejemplos portables. El agente ejecuta los comandos y prepara snapshots, anotaciones y tareas internas. Nunca son requisitos que deba completar el usuario.

```text
python eds.py --db private/memory.sqlite3 start --client demo --project ensayo --purpose comparar --audience conduccion --relation cohort_process --snapshot private/snapshot.json
python eds.py --db private/memory.sqlite3 sync private/snapshot.json --client demo --project ensayo
python eds.py --db private/memory.sqlite3 learn referencia.pptx --client demo --project ensayo --purpose comparar --audience conduccion
python eds.py --db private/memory.sqlite3 retrieve --client demo --project ensayo --purpose comparar --audience conduccion --relation cohort_process
python eds.py --db private/memory.sqlite3 decide criterio valor --scope project --client demo --project ensayo
python eds.py --db private/memory.sqlite3 recall --client demo --project ensayo
python eds.py --db private/memory.sqlite3 export private/portable.jsonl
python eds.py --db private/memory.sqlite3 rebuild private/portable.jsonl private/rebuilt.sqlite3
```

El snapshot registra `schema: 1`, `authenticated_read`, `files`, filas de `catalog` y `decisions`, y sólo exports locales autorizados cuando se requieren. El marcador `authenticated_read` debe describir una lectura real del conector: no acredita conexión por sí solo. Se leen metadatos, pestañas, encabezados, columnas, fórmulas y notas reales antes de escribir. El plan aditivo se revalida contra celdas vacías, se escribe sólo en el destino autorizado y se confirma por lectura posterior antes de `ack`. No alterar IDs, anotaciones ni fórmulas existentes.

`learn --temporary` analiza sin memoria duradera. `--synthetic` aísla pruebas de aceptación de la biblioteca editorial. Los ámbitos son `project`, `client`, `rube` y `general`; los dos últimos requieren autorización explícita para decisiones transversales (`--explicit-global`). Una aprobación concreta no se promueve a regla global. `state` registra rechazo/retiro e historial; `pattern` recibe una ficha con evidencia y límites; `import-criteria` integra memoria local anterior y `seed-ppteador` referencia el corpus local sin publicarlo.

`start` sin snapshot marca `pending_connector_read` y `offline`; no se considera una consulta a Drive. No hay autenticación embebida, daemon ni carga automática de originales. El coordinador ejecuta los conectores autorizados y conserva configuración, colas, SQLite, exports y decisiones dentro del área privada. Antes de generar, filtra por alcance, cliente, propósito, audiencia y relación; registra los IDs recuperados, los aplicados y su efecto. Rechazados y retirados no se usan como modelos.

## Límites y fortalecimiento

- Curaduría: procedencia, versiones, aprobación, modelos y contraejemplos.
- Dirección/Narrativa: comprensión del proyecto y dependencias de PPTeador; estado, opciones y riesgos de ExecutiveVision cuando esté disponible.
- Arte/Composición: relación visual, identidad del cliente y medidas reales.
- Datos: significado, unidad, universo, cortes y comparabilidad.
- Producción: archivo nativo, render, reparación y edición comprobada.
- Revisión: fuente, resultado visual y límites; Cerbero conserva el gate de integración.

Se detectan los perfiles ya existentes **Visual Storyteller**, **Graffitero** y **Cerbero**; no se crean alias duplicados. Las metodologías disponibles se distinguen de herramientas efectivamente integradas. Figma se mantiene en consulta. PPTeador no se reescribe para resolver enrutamiento. Sus datos de Salud, geometrías particulares y paletas no se convierten en reglas universales. Pesos de rúbricas no calibradas y premios por página, nombre de variante u orden de candidatos no demuestran excelencia.

## Reversión y pruebas

```text
python scripts/eds-catalog.py restore /ruta/al/respaldo/restore.json --apply
python -m unittest discover -s scripts/tests -p test_eds_catalog.py -v
```

La reversión compara el hash instalado antes de restituir o quitar cada archivo. Si alguien lo editó después, lo conserva y lo informa. Para runtime y memoria, usar el manifiesto y procedimiento de IA-GOV. No declarar éxito global si faltan invocación real, prueba visual o una sincronización requerida.
