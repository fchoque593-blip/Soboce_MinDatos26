# Revisión del "100 %" y alternativa de combustible

## 1. ¿Por qué sale 100 %?
- El 100 % es del **árbol sin límite de profundidad en entrenamiento**: memoriza. En prueba aleatoria da 92.8 %.
- El dataset es **sintético** (hoja `Notas_Metodologicas`) y muy regular: costo = litros x precio; emisiones = litros x 0.00268.
  Usar costos, consumos o emisiones para predecir el CDO sería fuga de información.
- El 100 % de lotes críticos post-subsidio es consecuencia de la definición (precio alto => CDO sobre el P75).
- **Validación temporal** (`results/validacion_clasificacion.csv`): en el último bloque (oct-2024 a ago-2026) el árbol de profundidad 2
  cae a 61.1 % porque entrenó sin cambios de precio. La regresión logística da 96.7 %.

## 2. Metas de regresión de la Fase 1 (prueba 80/20)
- Consumo de diésel: R2 = 0.958 (random forest).
- Costo de producción: R2 = 0.27 y RMSE ~ 20 Bs/Ton. **No cumple** R2 >= 0.88 ni RMSE < 5.

## 3. Alternativa: gas natural en el transporte (simulación)
Base DS 5676: diésel Bs 18.14/L, CDO 102.85 Bs/Ton (solo 34 lotes). GNV Bs 2.73/m3; 1.10 m3 por litro (supuesto).

| Escenario | CDO (Bs/Ton) | Reducción | Ahorro de combustible (M Bs/año) |
|---|---|---|---|
| 25 % flota, dual (50 % sustitución) | 95.25 | 7.4 % | 23.7 |
| 25 % flota, GNV dedicado | 87.65 | 14.8 % | 47.3 |
| 40 % flota, GNV dedicado | 78.53 | 23.7 % | 75.7 |
| 25 % de lotes con rutas más largas, dedicado | 80.1 | 22 % aprox. | 70.7 |

- La meta de 78.5 **no se alcanza con 25 % de la flota** elegida al azar; requiere ~40 % dedicada o ~80 % dual.
- Priorizar rutas largas cubre 37.3 % de los litros de transporte con 25 % de los lotes.

### Límites
- El ahorro es **bruto**: no incluye inversión en vehículos, conversión, estaciones, mantenimiento ni pérdida de potencia o carga.
- Rutas largas con camión pesado probablemente requieren GNL (autonomía); aquí se usó precio de GNV, no de GNL.
- Falta confirmar que el precio de GNV aplique a una flota industrial.
- El co-procesamiento (AFR: residuos, biomasa) reemplaza combustible **del horno**, no diésel; el dataset no tiene consumo del horno, por eso no se simula.
Base: precio aplicado en el dataset Bs 18.14/L (el DS 5676 fijó transitoriamente Bs 18).

## 4. Actualización posterior a los datos (terminan el 28-ago-2026)
Según prensa: referencial para grandes consumidores Bs 16.50 (3-sep); DS 5716 retiró la subvención general (19-sep, Bs 17.95); subió a Bs 20.57 (24-nov) y bajó a Bs 18.86 (30-nov), Precio Final Regulado según la ANH. No se confirmó que 18.86 aplique a grandes consumidores.
## Fuentes
- https://www.reduno.com.bo/economia/precio-referencial-del-diesel-baja-de-bs-18-a-bs-16-50-quienes-pagaran-este-precio-202694104335
- https://www.reduno.com.bo/noticias/diesel-estos-fueron-los-cambios-de-precio-desde-que-se-elimino-la-subvencion-2026113062140
- https://eldeber.com.bo/pais/anh-ajusta-baja-precio-litro-diesel-bs-18-86_1796012795
- https://www.reduno.com.bo/economia/gobierno-congela-el-precio-de-los-combustibles-conozca-que-establece-el-decreto-202671063212
- https://www.cemnet.com/News/story/181946/soboce-develops-alternative-fuel-project-at-viacha-plant.html
