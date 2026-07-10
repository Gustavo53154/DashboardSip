"""
Mockup del Dashboard: Participacion SIP - Plaza Vea La Molina
Imagen generada con matplotlib para que sirva de guia de diseno.
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.gridspec import GridSpec
import numpy as np
from datetime import date, timedelta

# ---------- Datos de muestra ----------
np.random.seed(42)
inicio = date(2026, 6, 1)
fin = date(2026, 7, 10)
dias = [(inicio + timedelta(days=i)) for i in range((fin - inicio).days + 1)]
debito_por_dia = np.clip(np.random.normal(2.8, 1.2, len(dias)), 0.1, 4.8)
total_por_dia = debito_por_dia + np.random.uniform(5, 18, len(dias))
total_por_dia = np.clip(total_por_dia, 0.5, 25)

cajeros = [
    "Maria Garcia", "Jose Rodriguez", "Ana Lopez", "Carlos Martinez",
    "Rosa Hernandez", "Luis Gonzalez", "Pedro Ramirez", "Lucia Torres",
    "Miguel Flores", "Patricia Rivera",
]
top_debito = np.sort(np.random.uniform(1.5, 4.5, 10))[::-1]
top_total = top_debito + np.random.uniform(3, 15, 10)

# ---------- Colores ----------
BG = "#F4F6FA"
CARD = "#FFFFFF"
PRIMARY = "#2563EB"
ACCENT = "#F59E0B"
GREEN = "#10B981"
PURPLE = "#8B5CF6"
RED = "#EF4444"
DARK = "#1E293B"
GREY = "#64748B"
LIGHT_GREY = "#E2E8F0"
TEAL = "#0EA5E9"
PINK = "#EC4899"

# ---------- Figura ----------
fig = plt.figure(figsize=(22, 13.5), facecolor=BG)
gs = GridSpec(4, 6, figure=fig,
              height_ratios=[0.55, 0.55, 2.2, 2.2],
              hspace=0.45, wspace=0.3,
              left=0.04, right=0.97, top=0.95, bottom=0.03)

# ---------- 1) HEADER ----------
ax_head = fig.add_subplot(gs[0, :])
ax_head.set_facecolor(BG)
ax_head.set_xlim(0, 1); ax_head.set_ylim(0, 1)
ax_head.axis("off")

# Tarjeta header
head_card = FancyBboxPatch((0.0, 0.05), 1.0, 0.9,
                           boxstyle="round,pad=0.005,rounding_size=0.015",
                           facecolor=CARD, edgecolor=LIGHT_GREY, lw=1, transform=ax_head.transAxes)
ax_head.add_patch(head_card)
# Barra lateral azul
ax_head.add_patch(Rectangle((0.0, 0.05), 0.008, 0.9, color=PRIMARY, transform=ax_head.transAxes))
# Titulo
ax_head.text(0.02, 0.55, "Dashboard de Participacion SIP",
             fontsize=22, fontweight="bold", color=DARK, transform=ax_head.transAxes, va="center")
ax_head.text(0.02, 0.22, "Plaza Vea La Molina  -  Tarjeta SIP  |  Debito y Total",
             fontsize=12, color=GREY, transform=ax_head.transAxes, va="center")
# Indicador actualizado
ax_head.add_patch(FancyBboxPatch((0.74, 0.42), 0.10, 0.30,
                                  boxstyle="round,pad=0.005,rounding_size=0.02",
                                  facecolor="#ECFDF5", edgecolor=GREEN, lw=1, transform=ax_head.transAxes))
ax_head.text(0.79, 0.57, "EN VIVO", fontsize=10, fontweight="bold",
             color=GREEN, transform=ax_head.transAxes, ha="center", va="center")
ax_head.text(0.86, 0.57, "Ult. act.: 10/07/2026 19:15",
             fontsize=10, color=GREY, transform=ax_head.transAxes, va="center")
# Boton exportar
ax_head.add_patch(FancyBboxPatch((0.86, 0.10), 0.12, 0.32,
                                  boxstyle="round,pad=0.005,rounding_size=0.02",
                                  facecolor=PRIMARY, edgecolor="none", transform=ax_head.transAxes))
ax_head.text(0.92, 0.26, "Exportar PDF", fontsize=11, fontweight="bold",
             color="white", transform=ax_head.transAxes, ha="center", va="center")

# ---------- 2) FILTROS ----------
ax_filt = fig.add_subplot(gs[1, :])
ax_filt.set_facecolor(BG)
ax_filt.set_xlim(0, 1); ax_filt.set_ylim(0, 1)
ax_filt.axis("off")

filt_card = FancyBboxPatch((0.0, 0.05), 1.0, 0.9,
                           boxstyle="round,pad=0.005,rounding_size=0.015",
                           facecolor=CARD, edgecolor=LIGHT_GREY, lw=1, transform=ax_filt.transAxes)
ax_filt.add_patch(filt_card)
ax_filt.text(0.015, 0.78, "Filtros", fontsize=12, fontweight="bold",
             color=DARK, transform=ax_filt.transAxes, va="center")
ax_filt.text(0.015, 0.42, "Periodo de analisis  -  Cajero  -  Operador  -  Tipo de participacion",
             fontsize=9, color=GREY, transform=ax_filt.transAxes, va="center")

# Selector rango de fechas
ax_filt.add_patch(FancyBboxPatch((0.10, 0.30), 0.20, 0.55,
                                  boxstyle="round,pad=0.005,rounding_size=0.02",
                                  facecolor="#F1F5F9", edgecolor=LIGHT_GREY, lw=1, transform=ax_filt.transAxes))
ax_filt.text(0.105, 0.74, "Rango de fechas", fontsize=8, color=GREY,
             transform=ax_filt.transAxes, va="center")
ax_filt.text(0.105, 0.42, "01/06/2026  -  10/07/2026", fontsize=11, fontweight="bold",
             color=DARK, transform=ax_filt.transAxes, va="center")
ax_filt.text(0.282, 0.42, "[+]", fontsize=11, color=PRIMARY, fontweight="bold",
             transform=ax_filt.transAxes, va="center", ha="center")

# Selector cajero
ax_filt.add_patch(FancyBboxPatch((0.32, 0.30), 0.18, 0.55,
                                  boxstyle="round,pad=0.005,rounding_size=0.02",
                                  facecolor="#F1F5F9", edgecolor=LIGHT_GREY, lw=1, transform=ax_filt.transAxes))
ax_filt.text(0.325, 0.74, "Cajero", fontsize=8, color=GREY,
             transform=ax_filt.transAxes, va="center")
ax_filt.text(0.325, 0.42, "Todos los cajeros", fontsize=11, fontweight="bold",
             color=DARK, transform=ax_filt.transAxes, va="center")
ax_filt.text(0.482, 0.42, "v", fontsize=11, color=PRIMARY, fontweight="bold",
             transform=ax_filt.transAxes, va="center", ha="center")

# Selector operador
ax_filt.add_patch(FancyBboxPatch((0.52, 0.30), 0.16, 0.55,
                                  boxstyle="round,pad=0.005,rounding_size=0.02",
                                  facecolor="#F1F5F9", edgecolor=LIGHT_GREY, lw=1, transform=ax_filt.transAxes))
ax_filt.text(0.525, 0.74, "Operador", fontsize=8, color=GREY,
             transform=ax_filt.transAxes, va="center")
ax_filt.text(0.525, 0.42, "Todos", fontsize=11, fontweight="bold",
             color=DARK, transform=ax_filt.transAxes, va="center")
ax_filt.text(0.662, 0.42, "v", fontsize=11, color=PRIMARY, fontweight="bold",
             transform=ax_filt.transAxes, va="center", ha="center")

# Botones rapidos (periodo)
botones = [("Hoy", 0.71, PRIMARY), ("Ayer", 0.755, "#E0E7FF"), ("Semana", 0.815, "#E0E7FF"),
           ("Mes", 0.875, "#E0E7FF"), ("Personalizado", 0.92, "#F1F5F9")]
for texto, x, color in botones:
    ax_filt.add_patch(FancyBboxPatch((x, 0.32), 0.06, 0.52,
                                      boxstyle="round,pad=0.003,rounding_size=0.02",
                                      facecolor=color, edgecolor="none" if color == PRIMARY else LIGHT_GREY,
                                      lw=0.8, transform=ax_filt.transAxes))
    txt_color = "white" if color == PRIMARY else DARK
    ax_filt.text(x + 0.03, 0.58, texto, fontsize=9, fontweight="bold",
                 color=txt_color, transform=ax_filt.transAxes, ha="center", va="center")

# ---------- 3) KPI CARDS ----------
def kpi_card(ax, x, y, w, h, label, valor, sub, color, icono):
    card = FancyBboxPatch((x, y), w, h,
                          boxstyle="round,pad=0.005,rounding_size=0.02",
                          facecolor=CARD, edgecolor=LIGHT_GREY, lw=1, transform=ax.transAxes)
    ax.add_patch(card)
    # Barra color lateral
    ax.add_patch(Rectangle((x, y), 0.006, h, color=color, transform=ax.transAxes))
    # Icono
    ax.add_patch(FancyBboxPatch((x + 0.018, y + h - 0.35), 0.07, 0.28,
                                 boxstyle="round,pad=0.005,rounding_size=0.03",
                                 facecolor=color, edgecolor="none", alpha=0.15, transform=ax.transAxes))
    ax.text(x + 0.053, y + h - 0.21, icono, fontsize=18, color=color,
            transform=ax.transAxes, ha="center", va="center", fontweight="bold")
    # Label
    ax.text(x + 0.10, y + h - 0.20, label, fontsize=10, color=GREY,
            transform=ax.transAxes, va="center")
    # Valor
    ax.text(x + 0.018, y + 0.20, valor, fontsize=22, fontweight="bold",
            color=DARK, transform=ax.transAxes, va="center")
    # Subtexto / variacion
    ax.text(x + 0.018, y + 0.05, sub, fontsize=9, color=color,
            transform=ax.transAxes, va="center", fontweight="bold")

ax_kpi = fig.add_subplot(gs[2, :])
ax_kpi.set_facecolor(BG)
ax_kpi.set_xlim(0, 1); ax_kpi.set_ylim(0, 1)
ax_kpi.axis("off")

# 5 KPI cards distribuidos en una fila (ancho aprox 0.19, gap 0.005)
kpis = [
    ("PARTICIPACION TOTAL SIP", "S/ 14,235.60", "+12.3% vs periodo anterior", GREEN, "S/"),
    ("PARTICIPACION DEBITO SIP", "S/ 3,128.40", "+5.1% vs periodo anterior", PRIMARY, "DB"),
    ("PROMEDIO TOTAL POR REGISTRO", "S/ 13.00", "1,095 registros", PURPLE, "AV"),
    ("DIFERENCIA TOTAL - DEBITO", "S/ 11,107.20", "Ratio: 4.55x", ACCENT, "D"),
    ("CAJEROS ACTIVOS", "50", "De 50 disponibles", TEAL, "#"),
]
xs = np.linspace(0.0, 0.81, 5)
for x, (lbl, val, sub, col, ic) in zip(xs, kpis):
    kpi_card(ax_kpi, x, 0.10, 0.19, 0.85, lbl, val, sub, col, ic)

# ---------- 4) FILA DE GRAFICOS PRINCIPALES ----------
# 4a) Line chart: evolucion diaria Debito vs Total
ax_line = fig.add_subplot(gs[3, :3])
ax_line.set_facecolor(CARD)
x = np.arange(len(dias))
ax_line.plot(x, debito_por_dia, color=PRIMARY, lw=2.2, label="Debito SIP", marker="o", markersize=3)
ax_line.fill_between(x, debito_por_dia, alpha=0.12, color=PRIMARY)
ax_line.plot(x, total_por_dia, color=GREEN, lw=2.2, label="Total SIP", marker="o", markersize=3)
ax_line.fill_between(x, total_por_dia, alpha=0.12, color=GREEN)
ax_line.set_title("Evolucion Diaria de Participacion SIP", fontsize=13,
                  fontweight="bold", color=DARK, loc="left", pad=10)
ax_line.text(0.0, 1.02, "Debito y Total por dia (S/.)",
             fontsize=9, color=GREY, transform=ax_line.transAxes)
# Etiquetas de ejes
xticks = np.linspace(0, len(dias) - 1, 8).astype(int)
ax_line.set_xticks(xticks)
ax_line.set_xticklabels([dias[i].strftime("%d/%m") for i in xticks], fontsize=8, color=GREY)
ax_line.set_ylim(0, 28)
ax_line.set_ylabel("S/.", fontsize=9, color=GREY)
ax_line.tick_params(axis="y", labelsize=8, colors=GREY)
ax_line.grid(True, alpha=0.25, linestyle="--", color=LIGHT_GREY)
ax_line.spines["top"].set_visible(False)
ax_line.spines["right"].set_visible(False)
ax_line.spines["left"].set_color(LIGHT_GREY)
ax_line.spines["bottom"].set_color(LIGHT_GREY)
# Leyenda
leg = ax_line.legend(loc="upper left", frameon=False, fontsize=9)

# 4b) Bar chart horizontal: top cajeros
ax_bar = fig.add_subplot(gs[3, 3:5])
ax_bar.set_facecolor(CARD)
y_pos = np.arange(len(cajeros))
ax_bar.barh(y_pos - 0.20, top_debito, height=0.38, color=PRIMARY, label="Debito")
ax_bar.barh(y_pos + 0.20, top_total, height=0.38, color=GREEN, label="Total")
ax_bar.set_yticks(y_pos)
ax_bar.set_yticklabels(cajeros, fontsize=8, color=DARK)
ax_bar.invert_yaxis()
ax_bar.set_title("Top 10 Cajeros por Participacion", fontsize=13,
                 fontweight="bold", color=DARK, loc="left", pad=10)
ax_bar.text(0.0, 1.02, "Suma acumulada en el periodo", fontsize=9,
            color=GREY, transform=ax_bar.transAxes)
ax_bar.set_xlabel("S/.", fontsize=9, color=GREY)
ax_bar.tick_params(axis="x", labelsize=8, colors=GREY)
ax_bar.grid(True, alpha=0.25, linestyle="--", axis="x", color=LIGHT_GREY)
ax_bar.spines["top"].set_visible(False)
ax_bar.spines["right"].set_visible(False)
ax_bar.spines["left"].set_color(LIGHT_GREY)
ax_bar.spines["bottom"].set_color(LIGHT_GREY)
ax_bar.legend(loc="lower right", frameon=False, fontsize=8)

# 4c) Heatmap por dia de la semana
ax_hm = fig.add_subplot(gs[3, 5:])
ax_hm.set_facecolor(CARD)
# Dias: 4 semanas x 7 dias
semanas = ["Sem 1", "Sem 2", "Sem 3", "Sem 4", "Sem 5", "Sem 6"]
dias_sem = ["Lun", "Mar", "Mie", "Jue", "Vie", "Sab", "Dom"]
data_hm = np.random.uniform(0.5, 5, (6, 7))
im = ax_hm.imshow(data_hm, cmap="Blues", aspect="auto")
ax_hm.set_xticks(range(7))
ax_hm.set_xticklabels(dias_sem, fontsize=8, color=DARK)
ax_hm.set_yticks(range(6))
ax_hm.set_yticklabels(semanas, fontsize=8, color=DARK)
ax_hm.set_title("Heatmap: Debito SIP por Dia de la Semana", fontsize=13,
                fontweight="bold", color=DARK, loc="left", pad=10)
ax_hm.text(0.0, 1.02, "Promedio por dia-semana (S/.)", fontsize=9,
           color=GREY, transform=ax_hm.transAxes)
# Anotaciones
for i in range(6):
    for j in range(7):
        val = data_hm[i, j]
        color = "white" if val > 3.5 else DARK
        ax_hm.text(j, i, f"{val:.1f}", ha="center", va="center",
                   fontsize=7, color=color, fontweight="bold")

# ---------- Ajuste final ----------
for spine in ["top", "right", "left", "bottom"]:
    pass
plt.savefig("dashboard_sip.png", dpi=140, facecolor=BG, bbox_inches="tight")
print("Imagen guardada: dashboard_sip.png")
plt.show()
