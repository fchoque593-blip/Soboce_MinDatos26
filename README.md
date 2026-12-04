# Soboce_MinDatos26
Evaluación del impacto del incremento del precio del diésel en la industria cementera boliviana mediante minería de datos (CRISP-DM).
Materia: Minería de Datos.

**Integrantes:** Wara Jhoseany Callejas Mullisaca, Isabel Belen Castillo Miranda, Arnold Rodrigo Villa Lopez, Abril Michelle Cayllagua Marca, Daniel Gustavo Zambrana Rondon.

**Datos:** `data/Impacto_Diesel_Cementera_SOBOCE.xlsx`, 10 000 registros **sintéticos**; no son cifras oficiales de SOBOCE.

## Estructura
| Carpeta | Contenido |
|---|---|
| `data/` | dataset |
| `notebooks/` | 01 carga, 02 EDA, 03 reg. logística, 04 árbol, 05 K-Means, 06 evaluación CRISP-DM |
| `src/` | EDA, validación de modelos, simulación de combustible alternativo |
| `results/` | tablas y gráficos generados |
| `docs/` | informe, presentación y revisión |

## Ejecución (Python 3.10+)
```bash
pip install -r requirements.txt
python src/eda_baseline.py
python src/validacion_modelos.py
python src/combustible_alternativo.py
jupyter notebook   # abrir notebooks/ en orden (pip install notebook)
```

## Resultados principales
Ver `docs/revision_y_alternativa.md`. Simulación: con 40 % de la flota de transporte a GNV dedicado, el CDO bajo DS 5676 pasa de 102.85 a 78.53 Bs/Ton (ahorro bruto de combustible, sin inversión).

![Escenarios](results/escenarios_gnv.png)

## Flujo de trabajo (Git Flow)
`main` (estable) <- `develop` (integración) <- `feat/...` y `fix/...`, mediante Pull Requests.
