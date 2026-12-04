"""Reproduce el grafico de la diapositiva "El diesel cuesta casi 5 veces mas que hace un anio".

Datos: precio oficial del diesel por litro en Bolivia (decretos 5503/5516, 5676 y 5716)
y precio de la bolsa de cemento (Cadeco La Paz). Fuentes: Infobae, Gaceta Oficial,
Correo del Sur, ANH, El Dia.

Uso (desde la raiz del repositorio):
    python src/precio_diesel_cemento.py
Salida: results/precio_diesel_cemento.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "results" / "precio_diesel_cemento.png"

# Precio del diesel por litro (Bs)
etapas = [
    "Hasta dic-2025\n(subsidiado)",
    "Dic-2025\nDS 5503/5516",
    "Ago-2026\nGrandes consum.\nDS 5676",
    "Sep-2026\nTodos\nDS 5716",
]
precios = [3.72, 9.80, 18.00, 17.95]

# Cemento: precio de la bolsa (Bs)
cemento_inicio, cemento_fin = 50, 100

multiplo_diesel = precios[-1] / precios[0]
alza_cemento = (cemento_fin / cemento_inicio - 1) * 100


def main():
    colores = ["#9CA3AF"] * (len(precios) - 1) + ["#C0392B"]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    barras = ax.bar(etapas, precios, color=colores)
    for b, v in zip(barras, precios):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.3, f"{v:.2f}",
                ha="center", fontweight="bold")
    ax.set_title(f"El diesel paso de Bs {precios[0]:.2f} a Bs {precios[-1]:.2f} por litro "
                 f"({multiplo_diesel:.1f}x); la bolsa de cemento subio {alza_cemento:.0f}%",
                 loc="left", fontsize=11, fontweight="bold")
    ax.set_ylabel("Bs por litro")
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    fig.tight_layout()
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(SALIDA, dpi=150)
    print(f"Diesel: {multiplo_diesel:.1f}x | Cemento: +{alza_cemento:.0f}% | guardado en {SALIDA}")


if __name__ == "__main__":
    main()
