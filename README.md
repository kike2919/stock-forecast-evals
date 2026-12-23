# llm-evals

Analista de IA para acciones de EE. UU. que registra cada predicción antes de conocer el resultado y luego mide sus aciertos y errores.

> **Estado:** estructura inicial. Los módulos aún no tienen funcionalidad.

## Qué hará el MVP

- Seguir 10 acciones con datos de cierre diario: AAPL, MSFT, NVDA, AMZN, GOOGL, JPM, JNJ, XOM, WMT y CAT.
- Generar un informe por acción con hechos, inferencias, riesgos y fuentes.
- Estimar la probabilidad de que cada acción supere al S&P 500 en 5 sesiones.
- Comparar los resultados con un modelo estadístico simple.

No opera con dinero real ni da recomendaciones personalizadas.

## Arquitectura

`collector` → `indicators` → `agent` → `evaluator`

- **`collector`**: obtiene precios e informes oficiales.
- **`indicators`**: hace los cálculos con código comprobable.
- **`agent`**: interpreta los datos y emite predicciones con fuentes.
- **`evaluator`**: puntúa las predicciones vencidas.

Los datos se guardarán en SQLite, dentro de `data/`, que no se sube al repositorio.

## Desarrollo

Requiere [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest
```

Cuando se conecten las fuentes reales, copia `.env.example` a `.env` y añade tus claves.

## Fases

1. Datos e indicadores
2. Agente y registro de predicciones
3. Panel y evaluador
4. Tres meses de uso real

## Aviso

Proyecto experimental con fines informativos. No es asesoramiento de inversión.
