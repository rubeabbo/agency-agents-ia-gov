# Ingeniería y calidad · Cinco perfiles de VoltAgent para Codex

**Autoría original** de [VoltAgent](https://github.com/VoltAgent/awesome-codex-subagents) y [sus colaboradores](https://github.com/VoltAgent/awesome-codex-subagents/graphs/contributors). Copyright (c) 2026 VoltAgent. [Licencia MIT completa](LICENSE.txt). Cada enlace de origen apunta a la [revisión importada](https://github.com/VoltAgent/awesome-codex-subagents/tree/9abe3279a0aa4ee518381af800ca1062398f5433).

IA-Gov adaptó la configuración de los perfiles usados en ROGA para que sirvan en otros proyectos. Se conservaron las instrucciones técnicas y el permiso de cada original. Se quitaron el modelo y el esfuerzo fijos y se añadió una regla de alcance, privacidad, pruebas y delegación. CORE y EXPERIMENTAL indican el criterio de uso de IA-Gov.

| Ficha de Agency Agents | Uso | Cuándo convocarlo | Codex | Autoría y fuente |
|---|---|---|---|---|
| [.NET Framework 4.8 Expert](../../../application-development/application-development-voltagent-dotnet-framework-4-8-expert.md) | CORE | Resolver problemas de compatibilidad en aplicaciones Windows con .NET Framework 4.8. | [TOML](dotnet-framework-4.8-expert.toml) | [VoltAgent](https://github.com/VoltAgent/awesome-codex-subagents/blob/9abe3279a0aa4ee518381af800ca1062398f5433/categories/02-language-specialists/dotnet-framework-4.8-expert.toml) |
| [C# Developer](../../../application-development/application-development-voltagent-csharp-developer.md) | EXPERIMENTAL | Implementar servicios, APIs y flujos asíncronos en C# y .NET. | [TOML](csharp-developer.toml) | [VoltAgent](https://github.com/VoltAgent/awesome-codex-subagents/blob/9abe3279a0aa4ee518381af800ca1062398f5433/categories/02-language-specialists/csharp-developer.toml) |
| [Test Automator](../../../digital-quality/digital-quality-voltagent-test-automator.md) | CORE | Automatizar pruebas repetibles y cubrir regresiones de funciones críticas. | [TOML](test-automator.toml) | [VoltAgent](https://github.com/VoltAgent/awesome-codex-subagents/blob/9abe3279a0aa4ee518381af800ca1062398f5433/categories/04-quality-security/test-automator.toml) |
| [QA Expert](../../../digital-quality/digital-quality-voltagent-qa-expert.md) | EXPERIMENTAL | Evaluar riesgos y cobertura antes de una entrega, en modo de solo lectura. | [TOML](qa-expert.toml) | [VoltAgent](https://github.com/VoltAgent/awesome-codex-subagents/blob/9abe3279a0aa4ee518381af800ca1062398f5433/categories/04-quality-security/qa-expert.toml) |
| [MCP Developer](../../../application-development/application-development-voltagent-mcp-developer.md) | EXPERIMENTAL | Desarrollar servidores, clientes y herramientas del protocolo MCP. | [TOML](mcp-developer.toml) | [VoltAgent](https://github.com/VoltAgent/awesome-codex-subagents/blob/9abe3279a0aa4ee518381af800ca1062398f5433/categories/06-developer-experience/mcp-developer.toml) |

## Uso

En Agency Agents, actualizá el catálogo del fork y buscá el nombre de la ficha en Ingeniería de Aplicaciones o Calidad y Validación Digital. Para Codex podés usar directamente el TOML elegido en `.codex/agents/` del proyecto. Revisá antes si ya existe el mismo identificador. Evitá instalar dos variantes del mismo perfil. Conservá la licencia al redistribuirlos.

QA Expert trabaja en solo lectura. Los otros cuatro perfiles declaran escritura en el espacio de trabajo, sujeta a los permisos del entorno. Las fichas Markdown son las fuentes para el catálogo. Los TOML de esta carpeta conservan los permisos explícitos que el conversor general puede omitir. Agregar un perfil al catálogo no lo ejecuta.
