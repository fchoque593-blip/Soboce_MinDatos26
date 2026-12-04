"""Revisa por qué aparece 100 % y evalúa los modelos sin fuga de información."""
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split, TimeSeriesSplit
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, f1_score, r2_score, mean_squared_error

RAIZ = Path(__file__).resolve().parents[1]
OUT = RAIZ / "results"; OUT.mkdir(exist_ok=True)
df = pd.read_excel(RAIZ / "data" / "Impacto_Diesel_Cementera_SOBOCE.xlsx", sheet_name="Datos_SOBOCE_Bolivia")
df = df.sort_values(["Fecha", "ID"]).reset_index(drop=True)
df["CDO_Ton"] = df.Costo_Diesel_Total_Bs / df.Volumen_Produccion_Ton
OPER = ["Distancia_Prom_Transporte_Km", "Volumen_Produccion_Ton", "Horas_Operacion_Maquinaria", "Num_Vehiculos_Transporte"]
X = df[["Precio_Diesel_Aplicado_SOBOCE_Bs_Litro"] + OPER]

# 1) Identidades exactas del dataset: usarlas como predictores es fuga de información
print("== Identidades en los datos (error relativo máximo)")
print("costo = litros x precio:", (df.Costo_Diesel_Total_Bs / (df.Consumo_Diesel_Total_L * X.iloc[:, 0]) - 1).abs().max())
print("emisiones / litros (min, max):", (df.Emisiones_CO2_Ton / df.Consumo_Diesel_Total_L).agg(["min", "max"]).tolist())

# 2) Clasificación: el umbral P75 se calcula SOLO con entrenamiento
def etiquetas(tr, te):
    u = df.CDO_Ton.iloc[tr].quantile(.75)
    return (df.CDO_Ton.iloc[tr] > u).astype(int), (df.CDO_Ton.iloc[te] > u).astype(int)

idx = np.arange(len(df))
cortes = {"aleatoria 80/20": train_test_split(idx, test_size=.2, random_state=42)}
for i, c in enumerate(TimeSeriesSplit(n_splits=4).split(idx), 1):
    cortes[f"temporal {i}"] = c
modelos = {"arbol sin limite": lambda: DecisionTreeClassifier(random_state=42),
           "arbol profundidad 2": lambda: DecisionTreeClassifier(max_depth=2, random_state=42),
           "reg. logistica": lambda: make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))}
filas = []
for nc, (tr, te) in cortes.items():
    ytr, yte = etiquetas(tr, te)
    for nm, f in modelos.items():
        m = f().fit(X.iloc[tr], ytr); p = m.predict(X.iloc[te])
        filas.append([nc, df.Fecha.iloc[te].min(), df.Fecha.iloc[te].max(), nm,
                      accuracy_score(ytr, m.predict(X.iloc[tr])), accuracy_score(yte, p), f1_score(yte, p), yte.mean()])
cl = pd.DataFrame(filas, columns=["particion", "prueba_desde", "prueba_hasta", "modelo", "acc_train", "acc_test", "f1_test", "prop_criticos_test"])
cl.round(4).to_csv(OUT / "validacion_clasificacion.csv", index=False)
print(cl.round(3).to_string(index=False))

# 3) Regresión comprometida en la Fase 1 (metas: R2 >= 0.88; RMSE < 5 Bs/Ton en costo de producción)
Xr = pd.get_dummies(df[["Precio_Diesel_Aplicado_SOBOCE_Bs_Litro", "Tipo_Cambio_Oficial_BOB_USD", "Planta", "Tipo_Cemento"] + OPER])
tr, te = train_test_split(idx, test_size=.2, random_state=42)
res = []
for obj in ["Consumo_Diesel_Total_L", "Costo_Produccion_Bs_Ton"]:
    for nm, m in [("lineal", LinearRegression()), ("random forest", RandomForestRegressor(200, min_samples_leaf=5, random_state=42, n_jobs=-1))]:
        m.fit(Xr.iloc[tr], df[obj].iloc[tr])
        for conj, i in [("train", tr), ("test", te)]:
            p = m.predict(Xr.iloc[i])
            res.append([obj, nm, conj, r2_score(df[obj].iloc[i], p), mean_squared_error(df[obj].iloc[i], p) ** .5])
rg = pd.DataFrame(res, columns=["objetivo", "modelo", "conjunto", "R2", "RMSE"])
rg.round(4).to_csv(OUT / "validacion_regresion.csv", index=False)
print(rg.round(3).to_string(index=False))
