# Soboce_MinDatos26
Evaluación del impacto del incremento del precio del diésel en la industria cementera boliviana mediante minería de datos (CRISP-DM).
Materia: Minería de Datos.

**Integrantes:** Wara Jhoseany Callejas Mullisaca, Isabel Belen Castillo Miranda, Arnold Rodrigo Villa Lopez, Abril Michelle Cayllagua Marca, Daniel Gustavo Zambrana Rondon.

**Datos:** `data/Impacto_Diesel_Cementera_SOBOCE.xlsx`, 10 000 registros **sintéticos**; no son cifras oficiales de SOBOCE.

## Estructura
| Carpeta | Contenido |
|---|---|
| `data/` | dataset |
| `notebooks/` | 01 carga, 02 EDA, 03 reg. logística, 04 árbol, 05 K-Means, 06 evaluación CRISP-DM, 07 propuesta de solución con gas natural |
| `src/` | EDA, validación de modelos, simulación de combustible alternativo |
| `results/` | tablas y gráficos generados |
| `docs/` | informe, presentación y revisión |

## Ejecución (Python 3.10+)
```bash
pip install -r requirements.txt
python src/eda_baseline.py
python src/validacion_modelos.py
python src/combustible_alternativo.py
jupyter notebook   # abrir notebooks/ y ejecutarlos en orden, del 01 al 07
```

## Resultados principales
| Resultado | Valor | Dónde se genera |
|---|---|---|
| Participación del transporte en el consumo de diésel | 71,8 % | `notebooks/02_eda_y_analisis.ipynb` |
| CDO_Ton histórico / con el DS 5676 | 25,41 / 102,85 Bs/Ton | `notebooks/02_eda_y_analisis.ipynb` |
| Regresión logística, validación temporal (desde 2024) | Accuracy 91,0 %, recall 86,3 %, AUC 0,98 | `notebooks/03_regresion_logistica.ipynb` |
| Árbol de decisión, validación temporal (desde 2024) | Accuracy 70,8 %, recall 46,4 %, AUC 0,75 | `notebooks/04_arbol_decision.ipynb` |
| K-Means (K = 4) | Silhouette 0,24; grupos estables (ARI 0,96); rutas largas ≈ 138 Bs/Ton con el DS 5676 | `notebooks/05_kmeans.ipynb` |
| Gas natural en el 25 % de lotes con rutas más largas | CDO_Ton de 102,85 a ≈ 80,1 Bs/Ton | `src/combustible_alternativo.py` |
| Gas natural en el 40 % de la flota | CDO_Ton ≈ 78,5 Bs/Ton (meta) | `src/combustible_alternativo.py` |
| Costo de la misma energía con gas frente al diésel | Entre 82 % y 85 % menos (GNV Bs 2,73/m³ frente a diésel Bs 18,86/L) | `notebooks/07_solucion_gas_natural.ipynb` |
| Recuperación de la inversión por camión convertido | Unos 10 a 11 días con Bs 20.000; unos 3,5 meses con un costo 10 veces mayor | `notebooks/07_solucion_gas_natural.ipynb` |

La comparación final de modelos y el cumplimiento de los criterios de éxito están en `notebooks/06_evaluacion_crisp_dm.ipynb`. La propuesta de solución, con las fuentes de cada precio y factor técnico, está en `notebooks/07_solucion_gas_natural.ipynb`. Las cifras de gas natural son estimaciones de ahorro bruto de combustible, sin considerar la inversión en la conversión.

![Costo del diésel por tonelada antes y después de convertir camiones a gas](results/solucion_gnv/02_cdo_diesel_vs_gas.png)

## Flujo de trabajo (Git Flow)
`main` (estable) <- `develop` (integración) <- `feat/...` y `fix/...`, mediante Pull Requests revisados antes de integrarse.

## Aportes del equipo
| Integrante | Rama | Pull Request | Aporte |
|---|---|---|---|
| Abril Michelle Cayllagua Marca | `feat/abril-combustible-alternativo` | #4 | Estructura del repositorio, validación de modelos y simulación de gas natural (`src/`) |
| Isabel Belen Castillo Miranda | `feat/eda-limpieza`, `fix/metricas-evaluacion` | #6, #9 | Análisis exploratorio y preparación de datos (notebook 02); evaluación CRISP-DM (notebook 06) |
| Arnold Rodrigo Villa Lopez | `arnold/feat/modelo-arbol-decision` | #7 | Árbol de decisión con validación temporal (notebook 04) |
| Daniel Gustavo Zambrana Rondon | `feat/regresion-logistica` | #8 | Regresión logística con validación temporal (notebook 03) |
| Wara Jhoseany Callejas Mullisaca | `feat/modelo-clustering`, `feat/resumen-kmeans-gnv`, `docs/readme-final`, `feat/solucion-gas-natural` | #5, #10, #11, #13 | Segmentación K-Means (notebook 05), resumen de K-Means y gas natural en la evaluación, propuesta de solución con fuentes (notebook 07), revisión e integración de los Pull Requests |
