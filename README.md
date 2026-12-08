# Indicadores de un agente de atención

Servidor MCP en Python que responde cuatro indicadores de un agente que atiende clientes por chat: conversaciones del día, citas agendadas, tasa de agendamiento e incidentes abiertos. Guarda los datos en SQLite.

Lo generé con la plantilla pública de arquitectura limpia para Python de Bancolombia, [scaffold-clean-architecture-py](https://github.com/bancolombia/scaffold-clean-architecture-py), versión 1.3.1. Es un proyecto personal de estudio y no tiene relación con el banco.

Todos los datos son de ejemplo e inventados. Ninguno sale de un sistema real.

## Qué hace

| Herramienta MCP | Qué responde |
|---|---|
| `indicadores_del_dia(fecha)` | Conversaciones, citas agendadas, tasa de agendamiento e incidentes abiertos al cierre de ese día. Sin fecha, usa hoy. |
| `incidentes_abiertos()` | Los incidentes sin cerrar, del más grave al menos grave. |
| `registrar_incidente(titulo, severidad)` | Guarda un incidente nuevo. La severidad es baja, media o alta. |

## Cómo correrlo

Necesita Python 3.13 y [uv](https://docs.astral.sh/uv/).

```bash
uv sync
cp .env.example .env
uv run cargar-datos-ejemplo
uv run indicadores-agente
```

El servidor queda en `http://127.0.0.1:8000/mcp`. Con el servidor arriba, en otra terminal:

```bash
uv run python scripts/prueba_de_humo.py
```

La prueba de humo revisa que el servidor esté vivo, lista las herramientas y llama las dos de consulta. Esto responde `indicadores_del_dia` con los datos de ejemplo:

```json
{
  "fecha": "2026-12-08",
  "conversaciones": 40,
  "citas_agendadas": 10,
  "incidentes_abiertos": 3,
  "tasa_agendamiento": 0.25
}
```

Los datos de ejemplo cubren los 7 días que terminan el día en que se cargan. Para volver a cargarlos con la fecha de hoy: `uv run cargar-datos-ejemplo --reiniciar`.

## Cómo correr las pruebas

```bash
uv run pytest
uv run ruff check .
uv run mypy src/
uvx scaffold-ca-python==1.3.1 vs
```

Son 76 pruebas con 96 % de cobertura:

- Unitarias: los modelos y los casos de uso, con repositorios simulados.
- De adaptadores: las consultas SQL contra un SQLite en memoria.
- De integración (`src/tests/integration/`): un cliente MCP llama las herramientas sobre una base en archivo y pasa por todas las capas.

El pipeline de GitHub Actions (`.github/workflows/ci.yml`) corre estos mismos cuatro comandos en cada cambio.

## Arquitectura

El proyecto tiene las tres capas de la plantilla. `domain` guarda los modelos (`IndicadoresDia`, `Incidente`), los puertos que describen lo que se le pide a la base de datos y los casos de uso con las reglas, como que un día sin conversaciones tiene tasa 0; esta capa no importa nada de las otras dos. `infrastructure` guarda lo que habla con el exterior: los adaptadores que implementan los puertos con SQL sobre SQLite, el servidor MCP y el cargador de datos de ejemplo. `application` conecta las piezas con inyección de dependencias (wireup). El comando `scaffold vs` revisa que ningún archivo importe una capa que no le corresponde.

## Qué puso la plantilla y qué es mío

El primer commit es la salida de la plantilla sin editar, con los comandos que usé. El segundo trae los modelos, las reglas, las consultas SQL, las herramientas MCP, los datos de ejemplo y las pruebas. El tercero agrega el pipeline de GitHub Actions.

Un detalle que encontré al probar: el pipeline que genera la plantilla 1.3.1 revisa con ruff una carpeta `tests/` que no existe, porque las pruebas quedan en `src/tests/`, y por eso falla. Lo cambié a `ruff check .`.

El código lo escribí con apoyo de IA (Claude Code); yo definí la solución, la probé y respondo por ella.
