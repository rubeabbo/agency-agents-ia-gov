# Salud y mantenimiento de equipos

Convocá a Diagnóstico de Equipo para iniciar una revisión de solo lectura. El Arquitecto deriva las mediciones al Analista de Rendimiento y al Planificador de Mantenimiento. Cerbero valida cada entrega. La ejecución queda suspendida hasta que el usuario elija acciones específicas. El Auditor de Estabilidad compara los resultados.

Los perfiles describen el trabajo. El entorno debe imponer permisos y proporcionar los programas por separado. No se instala ningún servicio ni se activa monitoreo al leer el catálogo.

## Fuentes de terceros para revisar antes de instalar

- [brenordv/mcp-os-doctor](https://github.com/brenordv/mcp-os-doctor/tree/a53d631c5096aee81398ebec2ce6356ca6590787) · [ZIP de la versión](https://github.com/brenordv/mcp-os-doctor/archive/a53d631c5096aee81398ebec2ce6356ca6590787.zip)
- [crrristang726/windows-c-drive-cleanup-skill](https://github.com/crrristang726/windows-c-drive-cleanup-skill/tree/d20848191c8a66af6cc502d7b0898d125a4585c4) · [ZIP de la versión](https://github.com/crrristang726/windows-c-drive-cleanup-skill/archive/d20848191c8a66af6cc502d7b0898d125a4585c4.zip)
- [bleachbit/bleachbit](https://github.com/bleachbit/bleachbit/tree/e9c48cf4f120f3dccf0c70784197a5d7286707c8) · [ZIP de la versión](https://github.com/bleachbit/bleachbit/archive/e9c48cf4f120f3dccf0c70784197a5d7286707c8.zip)
- [laaielichter/Agentdisk](https://github.com/laaielichter/Agentdisk/tree/2a004098eb8d47cf8eed27184b405970d2392c1c) · [ZIP de la versión](https://github.com/laaielichter/Agentdisk/archive/2a004098eb8d47cf8eed27184b405970d2392c1c.zip)
- [Nongfsq/win11-storage-governance-kit](https://github.com/Nongfsq/win11-storage-governance-kit/tree/32216f480688cca85a4f7d5b955783493240af49) · [ZIP de la versión](https://github.com/Nongfsq/win11-storage-governance-kit/archive/32216f480688cca85a4f7d5b955783493240af49.zip)

Prueba de aceptación: si se aprueba A y se rechaza B, solo A puede ejecutarse. Si A cambió desde la vista previa deben quedar ambas pendientes. Sin herramientas disponibles, informar el bloqueo sin simular ejecución.

## Preparar una copia en Windows

[Descargar Preparar-Catalogo.ps1](https://raw.githubusercontent.com/rubeabbo/agency-agents-ia-gov/main/integrations/system-health/Preparar-Catalogo.ps1). Guardalo con esa extensión y revisalo antes de ejecutarlo con PowerShell. Requiere acceso a GitHub y una carpeta local configurada en Agency Agents. Si Windows bloquea el archivo, mantené la política de seguridad vigente.

El script lee la ruta activa, crea una carpeta nueva en tu perfil, compara los perfiles previos por SHA-256 y agrega cinco. Si confirma el total esperado, elegí la carpeta Catalogo que imprime en la configuración de Agency Agents y actualizá el índice. Para volver atrás elegí la ruta anterior. Los cinco ZIP quedan junto a Catalogo. Verificá que aparezcan cinco hashes y revisá advertencias. No se instala ni se ejecuta software de terceros.
