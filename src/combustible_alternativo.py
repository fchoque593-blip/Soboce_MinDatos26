"""Alternativa de solucion: sustituir parte del diesel de transporte por gas natural (GNV).
Es una SIMULACION: los supuestos estan arriba y se pueden cambiar."""
from pathlib import Path
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --- Supuestos ---
P_GNV = 2.73        # Bs/m3 (DS 5516, mantenido por DS 5652, jul-2026). Verificar vigencia y tarifa para flota industrial
M3_POR_L = 1.10     # m3 de gas por litro de diesel desplazado (supuesto; sensibilidad 1.0-1.3)
SUST_DUAL = 0.50    # fraccion de diesel reemplazada en motor dual (supuesto; depende del motor)
P_DIESEL = {"DS 5676 (dato, ago-2026)": None, "surtidor 30-nov-2026": 18.86}
META = 78.5         # Bs/Ton, meta de la Fase 1
LOTES_ANIO = 3 * 365

RAIZ = Path(__file__).resolve().parents[1]
OUT = RAIZ / "results"; OUT.mkdir(exist_ok=True)
df = pd.read_excel(RAIZ / "data" / "Impacto_Diesel_Cementera_SOBOCE.xlsx", sheet_name="Datos_SOBOCE_Bolivia")
b = df[df.Categoria_Precio_Diesel.str.contains("5676")].copy()
inv = 1 / b.Volumen_Produccion_Ton

def escenario(flota, sust, precio=None, m3=M3_POR_L, cobertura=None):
    p = b.Precio_Diesel_Aplicado_SOBOCE_Bs_Litro if precio is None else precio
    base = (b.Consumo_Diesel_Total_L * p * inv)
    litros = b.Consumo_Diesel_Transporte_L * (flota if cobertura is None else cobertura) * sust
    ahorro_lote = litros * (p - m3 * P_GNV)
    nuevo = base - ahorro_lote * inv
    return {"CDO_base": base.mean(), "CDO_nuevo": nuevo.mean(), "reduccion_pct": 100 * (1 - nuevo.mean() / base.mean()),
            "diesel_evitado_millones_L_anio": litros.mean() * LOTES_ANIO / 1e6,
            "ahorro_millones_Bs_anio": ahorro_lote.mean() * LOTES_ANIO / 1e6}

filas = []
for np_, precio in P_DIESEL.items():
    for tec, s in [("GNV dedicado", 1.0), ("Dual diesel-gas", SUST_DUAL)]:
        for f in (0.25, 0.40, 0.50):
            filas.append({"precio_diesel": np_, "tecnologia": tec, "flota_convertida": f, **escenario(f, s, precio)})
t = pd.DataFrame(filas); t.round(2).to_csv(OUT / "escenarios_gnv.csv", index=False)
print(t.round(2).to_string(index=False))

print("\nFlota minima para la meta de", META, "Bs/Ton (precio DS 5676)")
for tec, s in [("GNV dedicado", 1.0), ("Dual", SUST_DUAL)]:
    e = escenario(1, s); f = (e["CDO_base"] - META) / (e["CDO_base"] - e["CDO_nuevo"])
    print(f"  {tec}: {f:.0%}" + (" (no alcanzable)" if f > 1 else ""))

sens = pd.DataFrame([{"m3_por_litro": m, **escenario(.25, 1.0, m3=m)} for m in (1.0, 1.1, 1.2, 1.3)])
sens.round(2).to_csv(OUT / "sensibilidad_equivalencia.csv", index=False)
print("\nSensibilidad (25 % flota, GNV dedicado)\n", sens.round(2).to_string(index=False))

# Priorizacion: convertir primero el 25 % de lotes con rutas mas largas
largas = df.Distancia_Prom_Transporte_Km >= df.Distancia_Prom_Transporte_Km.quantile(.75)
cob = df.loc[largas, "Consumo_Diesel_Transporte_L"].sum() / df.Consumo_Diesel_Transporte_L.sum()
e = escenario(.25, 1.0, cobertura=cob)
pd.DataFrame([{"lotes_priorizados": .25, "litros_transporte_cubiertos": cob, **e}]).round(3).to_csv(OUT / "priorizacion_rutas_largas.csv", index=False)
print(f"\nPriorizando rutas largas: 25 % de lotes = {cob:.1%} de los litros; CDO {e['CDO_nuevo']:.1f}; ahorro {e['ahorro_millones_Bs_anio']:.1f} M Bs/anio")

g = t[t.precio_diesel.str.startswith("DS")].pivot(index="flota_convertida", columns="tecnologia", values="CDO_nuevo")
ax = g.plot(kind="bar", figsize=(8, 4.5), color=["#8fb8de", "#1f5a8a"], rot=0)
base = t.CDO_base.iloc[0]
ax.axhline(base, color="gray", ls=":", label=f"Base {base:.1f}"); ax.axhline(META, color="crimson", ls="--", label=f"Meta {META}")
for c in ax.containers: ax.bar_label(c, fmt="%.1f")
ax.set(ylim=(0, 125), ylabel="CDO_Ton (Bs/Ton)", xlabel="Fraccion de la flota de transporte convertida", title="Simulacion: gas natural en transporte (diesel DS 5676)")
ax.legend(ncol=2, fontsize=8); plt.tight_layout(); plt.savefig(OUT / "escenarios_gnv.png", dpi=150)
