# Military Barracks · Seguridad y protección

Pedile a Sentinel una revisión de solo lectura del equipo autorizado. El Arquitecto coordina Quartermaster y Pathfinder en paralelo. Watchtower consolida y Cerbero revisa. Los cuatro perfiles son propios. Reutilizan las funciones de Threat Intelligence Analyst, Threat Detection Engineer e Incident Responder de Security. El catálogo no instala sensores ni otorga permisos.

## Verificación antes de informar

Con Node 20 o superior, desde esta carpeta ejecutá `node verify.cjs` para consultar las versiones públicas o `node verify.cjs T1059.001 CVE-2021-44228` para validar identificadores independientes de ejemplo. No existe una asociación implícita entre ellos. El verificador descarga índices públicos y, si se piden técnicas, el paquete STIX Enterprise. Los ID se consultan localmente. Código 2 indica fuente incompleta. Para probar sin red usá `node verify.cjs --test`. Si el perfil se utiliza por separado, verificá directamente las fuentes oficiales. No hay tarea programada.

## Fuentes y criterio

- [MITRE Enterprise STIX](https://github.com/mitre-attack/attack-stix-data/tree/a8db2f52eb933c9c99060c123e088b3326d3a607) publicó 20.1 el 05/11/2026. Confirmá la versión en cada ejecución. [Historial](https://attack.mitre.org/resources/versions/).
- [Mappings Explorer](https://github.com/center-for-threat-informed-defense/mappings-explorer/tree/69c2e8e00661c965a757d59428b7cf2de5a74523) aporta asociaciones parciales. [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) documenta explotación conocida. Confirmá aplicabilidad con el fabricante.
- [UnitOneAI SecuritySkills](https://github.com/UnitOneAI/SecuritySkills/tree/70bc259bb01abb3015ad2ad859ad5253cbf0bcab) aporta métodos de triaje de CVE, alertas y priorización. El material de alertas cita v16. Se usa como antecedente y se exige revisar los identificadores vigentes. [Licencia MIT](https://github.com/UnitOneAI/SecuritySkills/blob/70bc259bb01abb3015ad2ad859ad5253cbf0bcab/LICENSE).

## Criterios de aceptación

Una CVE aplicable sin eventos se informa como exposición. Una TTP observada sin CVE conserva su evidencia independiente. Una fuente caída se marca pendiente. Si el evento puede corresponder a administración legítima, se conserva esa hipótesis. Ningún hallazgo autoriza cambios.

Si la red de la computadora falla, Sentinel puede consultar con el conector GitHub el [índice oficial](https://github.com/mitre-attack/attack-stix-data/blob/master/index.json) y el [espejo oficial KEV](https://github.com/cisagov/kev-data). Registrá versión o commit y fecha por separado. Una consulta incompleta nunca descarta vulnerabilidades.
