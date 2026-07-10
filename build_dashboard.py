"""
Dashboard interactivo de Participacion SIP - Plaza Vea La Molina.
"""
import random
import json
from datetime import date, timedelta
import pandas as pd

# ============================================================
# 1) GENERAR DATASET
# ============================================================
random.seed(2026)

NOMBRES = ["Maria","Jose","Juan","Ana","Carlos","Rosa","Luis","Carmen","Pedro","Lucia",
           "Miguel","Patricia","Jorge","Sofia","Ricardo","Isabel","Andres","Gabriela",
           "Fernando","Diana","Diego","Adriana","Roberto","Paola","Manuel","Claudia",
           "Daniel","Sandra","Eduardo","Monica","Alejandro","Veronica","Javier","Liliana",
           "Francisco","Cecilia","Antonio","Andrea","Cesar","Rocio","Hugo","Elena",
           "Raul","Silvia","Mario","Beatriz","Oscar","Natalia","Victor","Lorena"]
APELLIDOS = ["Garcia","Rodriguez","Lopez","Martinez","Hernandez","Gonzalez","Perez",
             "Sanchez","Ramirez","Torres","Flores","Rivera","Mendoza","Vargas","Castro",
             "Morales","Rojas","Delgado","Chavez","Paredes","Salazar","Quispe","Huaman",
             "Cordova","Cabrera","Soto","Aguilar","Carrasco","Espinoza","Fuentes","Guerrero",
             "Leon","Miranda","Ortega","Pacheco","Ramos","Silva","Toledo","Vega","Yanez",
             "Calderon","Campos","Diaz","Fernandez","Acosta","Bravo","Cardenas","Cruz",
             "Gutierrez","Herrera"]

usados = set()
cajeros = []
ops = list(range(1, 21)) + list(range(700, 1001))
random.shuffle(ops)
while len(cajeros) < 50:
    nombre = f"{random.choice(NOMBRES)} {random.choice(APELLIDOS)} {random.choice(APELLIDOS)}"
    if nombre in usados: continue
    usados.add(nombre)
    cajeros.append({"cajero": nombre, "operador": str(ops[len(cajeros) % len(ops)])})

filas = []
inicio = date(2026, 6, 1)
fin = date(2026, 7, 10)
d = inicio
while d <= fin:
    n = random.randint(25, 30)
    muestra = random.sample(cajeros, n)
    for c in muestra:
        if random.random() < 0.08:
            deb = round(random.uniform(5.00, 10.00), 2)
        else:
            deb = round(random.uniform(0.00, 5.00), 2)
        tot = round(random.uniform(deb + 0.01, 25.00), 2)
        filas.append({
            "fecha": d.isoformat(),
            "operador": c["operador"],
            "cajero": c["cajero"],
            "debito": deb,
            "total": tot,
        })
    d += timedelta(days=1)

df = pd.DataFrame(filas)
df["fecha"] = pd.to_datetime(df["fecha"])
df["dia_semana"] = df["fecha"].dt.day_name()
print(f"Registros: {len(df)} | {df['fecha'].min().date()} a {df['fecha'].max().date()}")

df_export = df.copy()
df_export["fecha"] = df_export["fecha"].dt.strftime("%Y-%m-%d")
datos_json = df_export.to_json(orient="records")
cajeros_unicos = sorted(df["cajero"].unique().tolist())
operadores_unicos = sorted(df["operador"].unique().tolist(), key=lambda x: int(x))
fecha_min = df["fecha"].min().strftime("%Y-%m-%d")
fecha_max = df["fecha"].max().strftime("%Y-%m-%d")
df.drop(columns=["dia_semana"]).to_csv("datos_sip.csv", index=False)

# ============================================================
# 2) HTML
# ============================================================
html = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Dashboard Participacion SIP - Plaza Vea La Molina</title>
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Segoe UI', Roboto, Arial, sans-serif; background: #F4F6FA; color: #1E293B; padding: 16px; }
.header { background: #fff; border-radius: 12px; padding: 16px 22px; box-shadow: 0 1px 3px rgba(0,0,0,.06); display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; border-left: 5px solid #2563EB; }
.header h1 { font-size: 20px; font-weight: 700; }
.header .sub { font-size: 11px; color: #64748B; margin-top: 3px; }
.badge { background: #ECFDF5; color: #10B981; padding: 5px 12px; border-radius: 20px; font-size: 11px; font-weight: 700; border: 1px solid #10B981; }
.export { background: #2563EB; color: #fff; padding: 8px 16px; border: none; border-radius: 6px; font-weight: 600; cursor: pointer; font-size: 12px; }
.export:hover { background: #1D4ED8; }

.control-bar { background: #fff; border-radius: 12px; padding: 14px 18px; box-shadow: 0 1px 3px rgba(0,0,0,.06); margin-bottom: 12px; }
.control-row { display: grid; grid-template-columns: 1.3fr 1.1fr 0.8fr 0.8fr 0.8fr 0.7fr 0.6fr; gap: 10px; align-items: end; }
.ctl label { font-size: 10px; color: #64748B; display: block; margin-bottom: 3px; font-weight: 700; text-transform: uppercase; letter-spacing: .3px; }
.ctl input, .ctl select { width: 100%; padding: 7px 9px; border: 1px solid #E2E8F0; border-radius: 6px; font-size: 12px; background: #F8FAFC; }
.ctl input:focus, .ctl select:focus { outline: 2px solid #2563EB; background: #fff; }
.ctl-fecha { display: flex; align-items: center; gap: 6px; }
.ctl-fecha input { flex: 1; }
.ctl-fecha span { color: #64748B; font-size: 11px; }
.quick-row { display: flex; gap: 6px; margin-top: 10px; flex-wrap: wrap; align-items: center; }
.quick-label { font-size: 10px; color: #64748B; font-weight: 700; text-transform: uppercase; letter-spacing: .3px; margin-right: 4px; }
.quick-btn { background: #E0E7FF; color: #1E293B; border: none; padding: 5px 14px; border-radius: 6px; font-size: 11px; font-weight: 600; cursor: pointer; transition: all .2s; }
.quick-btn:hover { background: #C7D2FE; }
.quick-btn.active { background: #2563EB; color: #fff; }
.clear-btn { background: #FEE2E2; color: #B91C1C; border: 1px solid #FCA5A5; padding: 5px 14px; border-radius: 6px; font-size: 11px; font-weight: 600; cursor: pointer; transition: all .2s; margin-left: 8px; }
.clear-btn:hover { background: #FECACA; }

.kpis { display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; margin-bottom: 12px; }
.kpi { background: #fff; border-radius: 12px; padding: 12px 14px; box-shadow: 0 1px 3px rgba(0,0,0,.06); border-left: 5px solid; position: relative; }
.kpi .lbl { font-size: 10px; color: #64748B; font-weight: 700; text-transform: uppercase; letter-spacing: .3px; }
.kpi .val { font-size: 20px; font-weight: 700; margin: 6px 0 3px; }
.kpi .sub { font-size: 10px; color: #64748B; font-weight: 600; }
.kpi .icon { position: absolute; right: 12px; top: 12px; font-size: 18px; opacity: .25; }
.kpi.c1 { border-color: #10B981; } .kpi.c1 .icon { color: #10B981; }
.kpi.c2 { border-color: #2563EB; } .kpi.c2 .icon { color: #2563EB; }
.kpi.c3 { border-color: #8B5CF6; } .kpi.c3 .icon { color: #8B5CF6; }
.kpi.c4 { border-color: #10B981; } .kpi.c4 .icon { color: #10B981; }
.kpi.c5 { border-color: #2563EB; } .kpi.c5 .icon { color: #2563EB; }
.kpi.c4 { border-color: #F59E0B; } .kpi.c5 { border-color: #F59E0B; }
.kpi.c4 { border-color: #10B981; } .kpi.c4 .icon { color: #10B981; }
.kpi.c5 { border-color: #F59E0B; } .kpi.c5 .icon { color: #F59E0B; }

.row { display: grid; gap: 12px; margin-bottom: 12px; }
.card { background: #fff; border-radius: 12px; padding: 14px 18px; box-shadow: 0 1px 3px rgba(0,0,0,.06); }
.card-header { display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 8px; margin-bottom: 6px; }
.card-title h3 { font-size: 13px; font-weight: 700; margin-bottom: 2px; }
.card-title .desc { font-size: 10px; color: #64748B; }
.card-controls { display: flex; gap: 5px; flex-wrap: wrap; align-items: center; }
.ctl-group { display: flex; gap: 3px; background: #F1F5F9; padding: 2px; border-radius: 6px; }
.ctl-btn { background: transparent; color: #475569; border: none; padding: 4px 9px; border-radius: 4px; font-size: 10px; font-weight: 600; cursor: pointer; transition: all .15s; }
.ctl-btn:hover { background: #E2E8F0; }
.ctl-btn.active { background: #2563EB; color: #fff; }
.ctl-select { padding: 4px 7px; border: 1px solid #E2E8F0; border-radius: 6px; font-size: 10px; font-weight: 600; background: #fff; color: #475569; }

.table-card { background: #fff; border-radius: 12px; padding: 14px 18px; box-shadow: 0 1px 3px rgba(0,0,0,.06); }
.table-card table { width: 100%; border-collapse: collapse; font-size: 12px; }
.table-card th { text-align: left; padding: 8px 10px; background: #F1F5F9; font-weight: 600; color: #475569; position: sticky; top: 0; }
.table-card td { padding: 6px 10px; border-bottom: 1px solid #F1F5F9; }
.table-card tr:hover td { background: #F8FAFC; }
.scroll { max-height: 320px; overflow-y: auto; }

.legend-semaforo { display: inline-flex; gap: 12px; align-items: center; font-size: 10px; font-weight: 600; margin-left: auto; }
.legend-semaforo span { display: inline-flex; align-items: center; gap: 4px; }
.legend-semaforo .dot { width: 10px; height: 10px; border-radius: 2px; display: inline-block; }
</style>
</head>
<body>

<div class="header">
  <div>
    <h1>Dashboard de Participacion SIP</h1>
    <div class="sub">Plaza Vea La Molina  &middot;  Tarjeta SIP  &middot;  Debito y Total (valores en %)</div>
  </div>
  <div style="display:flex; gap:12px; align-items:center;">
    <span class="badge">EN VIVO</span>
    <span style="font-size:10px; color:#64748B;">Ult. act.: <span id="ultAct"></span></span>
    <button class="export" onclick="exportarPNG()">Exportar PNG</button>
  </div>
</div>

<div class="control-bar">
  <div class="control-row">
    <div class="ctl"><label>Rango de fechas</label>
      <div class="ctl-fecha">
        <input type="date" id="fDesde" value="__F_MIN__">
        <span>a</span>
        <input type="date" id="fHasta" value="__F_MAX__">
      </div>
    </div>
    <div class="ctl"><label>Cajero</label>
      <select id="fCajero"><option value="">Todos</option></select>
    </div>
    <div class="ctl"><label>Operador</label>
      <select id="fOperador"><option value="">Todos</option></select>
    </div>
    <div class="ctl"><label>Metrica</label>
      <select id="fMetrica">
        <option value="debito">Debito</option>
        <option value="total">Total</option>
        <option value="ambos">Ambos</option>
      </select>
    </div>
    <div class="ctl"><label>Tipo de valor</label>
      <select id="fTipo">
        <option value="valor">Valor</option>
        <option value="cumplimiento">Cumplimiento</option>
      </select>
    </div>
    <div class="ctl"><label>Semana</label>
      <select id="fSemana"><option value="todas">Todas</option></select>
    </div>
    <div class="ctl"><label>Cant. Top</label>
      <select id="ctlTopCant">
        <option value="5">5</option>
        <option value="10" selected>10</option>
        <option value="15">15</option>
        <option value="20">20</option>
      </select>
    </div>
  </div>
  <div class="quick-row">
    <span class="quick-label">Periodo rapido:</span>
    <button class="quick-btn" data-periodo="hoy">Hoy</button>
    <button class="quick-btn" data-periodo="ayer">Ayer</button>
    <button class="quick-btn" data-periodo="semana">Esta semana</button>
    <button class="quick-btn" data-periodo="mes">Este mes</button>
    <button class="quick-btn" data-periodo="todos" id="btnTodos">Todo el periodo</button>
    <button class="quick-btn" data-periodo="personalizado">Personalizado</button>
    <button class="clear-btn" id="btnLimpiar">&#x2715; Limpiar filtros</button>
    <span class="legend-semaforo">
      <span style="color:#10B981"><span class="dot" style="background:#10B981"></span>&ge; 100% meta</span>
      <span style="color:#F59E0B"><span class="dot" style="background:#F59E0B"></span>80% - 99.99%</span>
      <span style="color:#EF4444"><span class="dot" style="background:#EF4444"></span>&lt; 80%</span>
    </span>
  </div>
</div>

<div class="kpis" id="kpis"></div>

<div class="row">
  <div class="card">
    <div class="card-header">
      <div class="card-title">
        <h3>Evolucion Diaria de Participacion SIP</h3>
        <div class="desc" id="evolDesc">% promedio por dia</div>
      </div>
    </div>
    <div id="chart_evolucion" style="height:300px;"></div>
  </div>
</div>

<div class="row">
  <div class="card">
    <div class="card-header">
      <div class="card-title">
        <h3>Promedio por Dia-Semana</h3>
        <div class="desc" id="barrasDesc">Barras con semaforo de cumplimiento de meta (D&#233;bito 4% &middot; Total 17.5%)</div>
      </div>
    </div>
    <div id="chart_barras" style="height:340px;"></div>
  </div>
</div>

<div class="row">
  <div class="card">
    <div class="card-header">
      <div class="card-title">
        <h3>Ranking de Cajeros</h3>
        <div class="desc" id="topDesc">% promedio por cajero (segun metrica)</div>
      </div>
      <div class="card-controls">
        <div class="ctl-group" id="ctlTopModo">
          <button class="ctl-btn active" data-modo="mejores">Mejores</button>
          <button class="ctl-btn" data-modo="peores">Peores</button>
          <button class="ctl-btn" data-modo="ambos">Ambos</button>
        </div>
      </div>
    </div>
    <div id="chart_top" style="height:420px;"></div>
  </div>
</div>

<div class="table-card">
  <h3 style="margin-bottom:6px; font-size:13px;">Detalle de Registros</h3>
  <div class="desc" id="tablaInfo" style="font-size:10px; margin-bottom:8px;">Cargando...</div>
  <div class="scroll" id="tablaScroll"></div>
</div>

<script>
const DATOS = __DATOS__;
const CAJEROS = __CAJEROS__;
const OPERADORES = __OPERADORES__;

const METAS = { debito: 4.00, total: 17.50 };

const selCaj = document.getElementById('fCajero');
CAJEROS.forEach(c => { const o = document.createElement('option'); o.value = c; o.textContent = c; selCaj.appendChild(o); });
const selOp = document.getElementById('fOperador');
OPERADORES.forEach(oper => { const op = document.createElement('option'); op.value = oper; op.textContent = oper; selOp.appendChild(op); });

document.getElementById('ultAct').textContent = new Date().toLocaleString('es-PE');

const state = { topModo: 'mejores' };

function obtenerFiltrados() {
  const desde = document.getElementById('fDesde').value;
  const hasta = document.getElementById('fHasta').value;
  const caj = document.getElementById('fCajero').value;
  const op = document.getElementById('fOperador').value;
  return DATOS.filter(r => {
    if (desde && r.fecha < desde) return false;
    if (hasta && r.fecha > hasta) return false;
    if (caj && r.cajero !== caj) return false;
    if (op && r.operador !== op) return false;
    return true;
  });
}

function fmtPct(v) { return v.toFixed(2) + '%'; }

function lunesDe(fechaStr) {
  const s = String(fechaStr).slice(0, 10);
  const parts = s.split('-');
  const dt = new Date(parseInt(parts[0]), parseInt(parts[1]) - 1, parseInt(parts[2]));
  const day = dt.getDay();
  const diff = (day === 0 ? -6 : 1 - day);
  const lunes = new Date(dt); lunes.setDate(dt.getDate() + diff);
  return lunes.getFullYear() + '-' + String(lunes.getMonth()+1).padStart(2,'0') + '-' + String(lunes.getDate()).padStart(2,'0');
}

function fmtFechaCorta(s) {
  const parts = String(s).slice(0, 10).split('-');
  return parts[2] + '/' + parts[1];
}

function clasificarSemaforo(valor, meta) {
  if (valor === null || valor === undefined) return 'red';
  const ratio = valor / meta;
  if (ratio >= 1.0) return 'green';
  if (ratio >= 0.8) return 'yellow';
  return 'red';
}

function colorSemaforo(cls) {
  return cls === 'green' ? '#10B981' : cls === 'yellow' ? '#F59E0B' : '#EF4444';
}

function getMetricas() {
  const m = document.getElementById('fMetrica').value;
  return m === 'ambos' ? ['debito', 'total'] : [m];
}

function getTipo() {
  return document.getElementById('fTipo').value;
}

function getValorParaMostrar(valorRaw, met) {
  // Devuelve el valor a mostrar (en raw o cumplimiento)
  if (getTipo() === 'cumplimiento') return (valorRaw / METAS[met]) * 100;
  return valorRaw;
}

function getEjeY() {
  return getTipo() === 'cumplimiento' ? '% Cumplimiento' : '% Promedio';
}

function getSuffixY() {
  return getTipo() === 'cumplimiento' ? '%' : '%';
}

function getMetaReferencia(met) {
  return getTipo() === 'cumplimiento' ? 100 : METAS[met];
}

function actualizarSelectSemanas() {
  const sel = document.getElementById('fSemana');
  const prev = sel.value;
  // Usar siempre el dataset completo, sin filtrar por rango de fechas
  const semanas = [...new Set(DATOS.map(r => lunesDe(r.fecha)))].sort();
  sel.innerHTML = '<option value="todas">Todas</option>';
  semanas.forEach((s,i) => {
    const o = document.createElement('option');
    o.value = s;
    o.textContent = 'Sem ' + (i+1) + ' (' + fmtFechaCorta(s) + ')';
    sel.appendChild(o);
  });
  if (prev && [...sel.options].some(o => o.value === prev)) sel.value = prev;
  else sel.value = 'todas';
}

// ============================================================
// KPIs
// ============================================================
function renderKPIs(datos) {
  const totTotal = datos.reduce((s,r) => s + r.total, 0);
  const totDeb = datos.reduce((s,r) => s + r.debito, 0);
  const promTotal = datos.length ? totTotal / datos.length : 0;
  const promDeb = datos.length ? totDeb / datos.length : 0;
  const cumTotal = datos.length ? (datos.filter(r => r.total >= METAS.total).length / datos.length * 100) : 0;
  const cumDeb = datos.length ? (datos.filter(r => r.debito >= METAS.debito).length / datos.length * 100) : 0;
  const cajerosUnicos = new Set(datos.map(r => r.cajero)).size;
  const kpis = [
    { c: 'c1', lbl: 'Participacion Total SIP', val: fmtPct(promTotal), sub: 'Promedio por registro', ic: '%' },
    { c: 'c2', lbl: 'Participacion Debito SIP', val: fmtPct(promDeb), sub: 'Promedio por registro', ic: 'D' },
    { c: 'c3', lbl: 'Cumplimiento Meta Total', val: cumTotal.toFixed(1) + '%', sub: 'Meta ' + METAS.total.toFixed(2) + '%  (' + datos.filter(r => r.total >= METAS.total).length + '/' + datos.length + ')', ic: 'T' },
    { c: 'c4', lbl: 'Cumplimiento Meta Debito', val: cumDeb.toFixed(1) + '%', sub: 'Meta ' + METAS.debito.toFixed(2) + '%  (' + datos.filter(r => r.debito >= METAS.debito).length + '/' + datos.length + ')', ic: 'D' },
    { c: 'c5', lbl: 'Registros en el Periodo', val: datos.length, sub: cajerosUnicos + ' cajeros', ic: '#' },
  ];
  document.getElementById('kpis').innerHTML = kpis.map(k => `
    <div class="kpi ${k.c}">
      <div class="lbl">${k.lbl}</div>
      <div class="val">${k.val}</div>
      <div class="sub">${k.sub}</div>
      <div class="icon">${k.ic}</div>
    </div>`).join('');
}

// ============================================================
// EVOLUCION
// ============================================================
function renderEvolucion(datos) {
  if (!datos.length) { Plotly.purge('chart_evolucion'); return; }
  const mets = getMetricas();
  const tipo = getTipo();
  const traces = [];
  const colors = { debito: '#2563EB', total: '#10B981' };
  const labels = { debito: 'Debito SIP', total: 'Total SIP' };

  mets.forEach(met => {
    const porDia = {};
    datos.forEach(r => { if (!porDia[r.fecha]) porDia[r.fecha] = {sum:0, n:0};
      porDia[r.fecha].sum += r[met]; porDia[r.fecha].n += 1; });
    const dias = Object.keys(porDia).sort();
    const vals = dias.map(d => getValorParaMostrar(porDia[d].sum / porDia[d].n, met));
    traces.push({
      x: dias, y: vals, type: 'scatter', mode: 'lines+markers',
      name: labels[met] + (tipo === 'cumplimiento' ? ' (% meta)' : ' (%)'),
      line: { color: colors[met], width: 2.5 }, marker: { size: 5 },
      fill: 'tozeroy', fillcolor: colors[met] + '1A',
      selectedpoints: [], unselected: { marker: { opacity: 1 } },
    });
  });

  // Lineas de meta
  const primerDia = traces[0] ? traces[0].x[0] : '';
  const ultimoDia = traces[0] ? traces[0].x[traces[0].x.length-1] : '';
  const shapes = [];
  const annotations = [];
  mets.forEach(met => {
    const metaVal = getMetaReferencia(met);
    shapes.push({
      type: 'line', x0: primerDia, x1: ultimoDia, y0: metaVal, y1: metaVal,
      line: { color: colors[met], width: 1.5, dash: 'dash' },
    });
    annotations.push({
      xref: 'paper', yref: 'y', x: 1, y: metaVal, xanchor: 'right', yanchor: 'bottom',
      text: 'Meta ' + (tipo === 'cumplimiento' ? '100%' : METAS[met].toFixed(2) + '%'),
      showarrow: false, font: { color: colors[met], size: 10, weight: 600 },
      bgcolor: 'rgba(255,255,255,.9)',
    });
  });

  document.getElementById('evolDesc').textContent =
    (tipo === 'cumplimiento' ? '% de cumplimiento de meta' : '% promedio por dia') +
    (mets.length > 1 ? ' (Debito y Total)' : '');

  Plotly.react('chart_evolucion', traces, {
    margin: { l: 55, r: 30, t: 10, b: 40 },
    xaxis: { gridcolor: '#E2E8F0', tickformat: '%d/%m' },
    yaxis: { title: getEjeY(), gridcolor: '#E2E8F0', ticksuffix: getSuffixY() },
    plot_bgcolor: '#fff', paper_bgcolor: '#fff',
    legend: { orientation: 'h', y: -0.2 },
    hovermode: 'x unified',
    shapes: shapes, annotations: annotations,
    dragmode: false, clickmode: 'none',
  }, {responsive: true, displaylogo: false, displayModeBar: false, modeBarButtonsToRemove: ['select2d','lasso2d']});
}

// ============================================================
// RANKING
// ============================================================
function renderTop(datos) {
  if (!datos.length) { Plotly.purge('chart_top'); return; }
  const mets = getMetricas();
  const tipo = getTipo();
  const colors = { debito: '#2563EB', total: '#10B981' };
  const labels = { debito: 'Debito', total: 'Total' };

  // Para "Ambos" ordenar por suma (o promedio) de ambas metricas
  const porCaj = {};
  datos.forEach(r => { if (!porCaj[r.cajero]) porCaj[r.cajero] = {};
    ['debito','total'].forEach(m => { porCaj[r.cajero][m] = (porCaj[r.cajero][m] || {sum:0,n:0}); porCaj[r.cajero][m].sum += r[m]; porCaj[r.cajero][m].n += 1; });
  });
  const arr = Object.entries(porCaj).map(([k,v]) => {
    const deb = v.debito.sum / v.debito.n;
    const tot = v.total.sum / v.total.n;
    const sortKey = mets.length > 1 ? (deb + tot) / 2 : (mets[0] === 'debito' ? deb : tot);
    return { nombre: k, debito: deb, total: tot, sortKey, n: v.debito.n };
  });
  arr.sort((a,b) => b.sortKey - a.sortKey);
  const n = parseInt(document.getElementById('ctlTopCant').value);
  let sel;
  if (state.topModo === 'mejores') sel = arr.slice(0, n);
  else if (state.topModo === 'peores') sel = arr.slice(-n).reverse();
  else {
    const mejores = arr.slice(0, n);
    const peores = arr.slice(-n).reverse();
    sel = [...peores, ...mejores];
  }
  const nombres = sel.map(c => c.nombre.split(' ').slice(0,2).join(' '));

  // Construir traces (uno por metrica) - colores por semaforo segun cumplimiento
  const traces = [];
  mets.forEach(met => {
    const rawVals = sel.map(c => c[met]);
    const vals = sel.map(c => getValorParaMostrar(c[met], met));
    const barColors = rawVals.map(v => colorSemaforo(clasificarSemaforo(v, METAS[met])));
    traces.push({
      type: 'bar', orientation: 'h', y: nombres, x: vals,
      name: labels[met] + (tipo === 'cumplimiento' ? ' (cum.)' : ''),
      marker: { color: barColors, line: { color: '#fff', width: 1 } },
      text: vals.map(v => (tipo === 'cumplimiento' ? v.toFixed(1) + '%' : v.toFixed(2) + '%')),
      textposition: 'outside',
      hovertemplate: '<b>%{y}</b><br>' + labels[met] + ': %{x:.2f}' + (tipo === 'cumplimiento' ? '% de meta' : '%') + '<extra></extra>',
      selectedpoints: [], unselected: { marker: { opacity: 1 } },
    });
  });

  document.getElementById('topDesc').textContent =
    (tipo === 'cumplimiento' ? '% de cumplimiento de meta' : '% promedio por cajero') +
    (mets.length > 1 ? ' (Debito y Total)' : '');

  // En modo Ambos usar group, sino single
  const barmode = mets.length > 1 ? 'group' : 'overlay';
  // Si solo 1 metrica y modo es "Ambos" (peores+mejores) usar overlay con colores por modo
  // Simplificado: si mets.length == 1, single trace
  if (mets.length === 1) traces[0].type = 'bar';

  const xTitle = (tipo === 'cumplimiento' ? '% Cumplimiento de meta' : '% Promedio') +
                 (mets.length > 1 ? ' (por metrica)' : ' (Meta ' + METAS[mets[0]].toFixed(2) + '%)');

  Plotly.react('chart_top', traces, {
    margin: { l: 120, r: 60, t: 10, b: 40 },
    plot_bgcolor: '#fff', paper_bgcolor: '#fff',
    barmode: barmode,
    xaxis: { title: xTitle, gridcolor: '#E2E8F0', ticksuffix: getSuffixY() },
    yaxis: { autorange: 'reversed', automargin: true },
    showlegend: mets.length > 1,
    legend: { orientation: 'h', y: -0.2 },
    dragmode: false, clickmode: 'none',
  }, {responsive: true, displaylogo: false, displayModeBar: false, modeBarButtonsToRemove: ['select2d','lasso2d']});
}

// ============================================================
// BARRAS POR DIA-SEMANA
// ============================================================
function renderBarras(datos) {
  if (!datos.length) { Plotly.purge('chart_barras'); return; }
  const mets = getMetricas();
  const tipo = getTipo();
  const filtroSemana = document.getElementById('fSemana').value;
  const colors = { debito: '#2563EB', total: '#10B981' };
  const labels = { debito: 'Debito', total: 'Total' };

  const datosFiltrados = filtroSemana === 'todas' ? datos : datos.filter(r => lunesDe(r.fecha) === filtroSemana);
  if (!datosFiltrados.length) { Plotly.purge('chart_barras'); return; }

  const orden = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
  const ordenEs = ['Lun','Mar','Mie','Jue','Vie','Sab','Dom'];

  const traces = [];
  const shapes = [];
  const annotations = [];
  mets.forEach(met => {
    const promPorDia = orden.map(d => {
      const vals = datosFiltrados.filter(r => r.dia_semana === d).map(r => r[met]);
      return vals.length ? vals.reduce((s,v) => s + v, 0) / vals.length : null;
    });
    const barColors = promPorDia.map(v => {
      if (v === null) return '#94A3B8';
      return colorSemaforo(clasificarSemaforo(v, METAS[met]));
    });
    traces.push({
      x: ordenEs, y: promPorDia.map(v => v === null ? null : getValorParaMostrar(v, met)),
      type: 'bar', name: labels[met] + (tipo === 'cumplimiento' ? ' (cum.)' : ''),
      marker: { color: barColors, line: { color: '#fff', width: 1 } },
      text: promPorDia.map(v => v === null ? '' :
        (tipo === 'cumplimiento' ? (v/METAS[met]*100).toFixed(1) + '%' : v.toFixed(2) + '%')),
      textposition: 'outside',
      hovertemplate: '<b>%{x}</b><br>' + labels[met] + ': %{y:.2f}' + (tipo === 'cumplimiento' ? '% meta' : '%') + '<extra></extra>',
      selectedpoints: [], unselected: { marker: { opacity: 1 } },
    });
    // Linea de meta
    const metaVal = getMetaReferencia(met);
    shapes.push({
      type: 'line', x0: -0.5, x1: 6.5, y0: metaVal, y1: metaVal,
      line: { color: colors[met], width: 2, dash: 'dash' },
    });
    annotations.push({
      xref: 'paper', yref: 'y', x: 1, y: metaVal, xanchor: 'right', yanchor: 'bottom',
      text: 'Meta ' + (tipo === 'cumplimiento' ? '100%' : METAS[met].toFixed(2) + '%'),
      showarrow: false, font: { color: colors[met], size: 10, weight: 700 },
      bgcolor: 'rgba(255,255,255,.9)',
    });
  });

  document.getElementById('barrasDesc').textContent =
    (tipo === 'cumplimiento' ? '% de cumplimiento de meta' : 'Barras con semaforo') +
    (mets.length > 1 ? ' (Debito y Total)' : '');

  const titulo = (mets.length > 1 ? 'Debito y Total' : (mets[0] === 'debito' ? 'Debito' : 'Total')) + ' SIP' +
                 (filtroSemana === 'todas' ? ' - Todas las semanas' : ' - ' + fmtFechaCorta(filtroSemana));

  Plotly.react('chart_barras', traces, {
    margin: { l: 55, r: 40, t: 30, b: 40 },
    plot_bgcolor: '#fff', paper_bgcolor: '#fff',
    barmode: 'group',
    xaxis: { gridcolor: '#E2E8F0' },
    yaxis: { title: getEjeY(), gridcolor: '#E2E8F0', ticksuffix: getSuffixY(), rangemode: 'tozero' },
    showlegend: mets.length > 1,
    legend: { orientation: 'h', y: -0.15 },
    title: { text: titulo, font: { size: 11, color: '#64748B' }, x: 0.5, xanchor: 'center' },
    shapes: shapes, annotations: annotations,
    dragmode: false, clickmode: 'none',
  }, {responsive: true, displaylogo: false, displayModeBar: false, modeBarButtonsToRemove: ['select2d','lasso2d']});
}

// ============================================================
// TABLA
// ============================================================
function renderTabla(datos) {
  const info = document.getElementById('tablaInfo');
  info.textContent = datos.length + ' registros en el periodo filtrado (mostrando max. 300)';
  const fmtFecha = f => String(f).slice(0, 10).split('-').reverse().join('/');
  const html = '<table><thead><tr><th>Fecha</th><th>Operador</th><th>Cajero</th><th>Debito %</th><th>Total %</th></tr></thead><tbody>' +
    datos.slice(0, 300).map(r =>
      '<tr><td>' + fmtFecha(r.fecha) + '</td><td>' + r.operador + '</td><td>' + r.cajero + '</td><td>' + r.debito.toFixed(2) + '%</td><td>' + r.total.toFixed(2) + '%</td></tr>'
    ).join('') + '</tbody></table>';
  document.getElementById('tablaScroll').innerHTML = html;
}

function renderAll() {
  const datos = obtenerFiltrados();
  actualizarSelectSemanas();
  renderKPIs(datos);
  renderEvolucion(datos);
  renderTop(datos);
  renderBarras(datos);
  renderTabla(datos);
}

['fDesde','fHasta','fCajero','fOperador','fMetrica','fTipo','ctlTopCant'].forEach(id => {
  document.getElementById(id).addEventListener('change', renderAll);
});

// Cuando se selecciona una semana especifica, actualizar el rango de fechas
// y deseleccionar los botones de periodo rapido
document.getElementById('fSemana').addEventListener('change', e => {
  const val = e.target.value;
  if (val !== 'todas') {
    // val es el lunes de la semana seleccionada
    const mondayDate = new Date(val + 'T00:00:00');
    const sundayDate = new Date(mondayDate);
    sundayDate.setDate(mondayDate.getDate() + 6);
    const fmt = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    document.getElementById('fDesde').value = fmt(mondayDate);
    document.getElementById('fHasta').value = fmt(sundayDate);
    document.querySelectorAll('.quick-btn').forEach(b => b.classList.remove('active'));
  }
  renderAll();
});

document.querySelectorAll('.quick-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.quick-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const hoy = new Date();
    const fmt = d => d.toISOString().slice(0,10);
    const offset = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };
    const lunes = (d) => { const x = new Date(d); const day = x.getDay(); const diff = (day === 0 ? -6 : 1 - day); x.setDate(x.getDate() + diff); return x; };
    const p = btn.dataset.periodo;
    if (p === 'hoy') { document.getElementById('fDesde').value = fmt(hoy); document.getElementById('fHasta').value = fmt(hoy); }
    else if (p === 'ayer') { const a = offset(hoy, -1); document.getElementById('fDesde').value = fmt(a); document.getElementById('fHasta').value = fmt(a); }
    else if (p === 'semana') { document.getElementById('fDesde').value = fmt(lunes(hoy)); document.getElementById('fHasta').value = fmt(offset(lunes(hoy), 6)); }
    else if (p === 'mes') { const m = new Date(hoy.getFullYear(), hoy.getMonth(), 1); document.getElementById('fDesde').value = fmt(m); document.getElementById('fHasta').value = fmt(hoy); }
    else if (p === 'todos') { document.getElementById('fDesde').value = '__F_MIN__'; document.getElementById('fHasta').value = '__F_MAX__'; }
    // Al usar periodo rapido, poner semana en "Todas"
    document.getElementById('fSemana').value = 'todas';
    renderAll();
  });
});

document.querySelectorAll('#ctlTopModo .ctl-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('#ctlTopModo .ctl-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    state.topModo = btn.dataset.modo;
    renderTop(obtenerFiltrados());
  });
});

// Boton limpiar filtros
document.getElementById('btnLimpiar').addEventListener('click', () => {
  document.getElementById('fDesde').value = '__F_MIN__';
  document.getElementById('fHasta').value = '__F_MAX__';
  document.getElementById('fCajero').value = '';
  document.getElementById('fOperador').value = '';
  document.getElementById('fMetrica').value = 'debito';
  document.getElementById('fTipo').value = 'valor';
  document.getElementById('fSemana').value = 'todas';
  document.getElementById('ctlTopCant').value = '10';
  document.querySelectorAll('.quick-btn').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('#ctlTopModo .ctl-btn').forEach(b => b.classList.remove('active'));
  document.querySelector('#ctlTopModo .ctl-btn[data-modo="mejores"]').classList.add('active');
  state.topModo = 'mejores';
  renderAll();
});

function exportarPNG() {
  alert('Use Ctrl+P para guardar como PDF, o el icono de camara de Plotly en cada grafico para PNG individual.');
}

renderAll();
window.addEventListener('resize', () => {
  Plotly.Plots.resize('chart_evolucion');
  Plotly.Plots.resize('chart_top');
  Plotly.Plots.resize('chart_barras');
});
</script>
</body>
</html>
"""

html = html.replace("__DATOS__", datos_json)
html = html.replace("__CAJEROS__", json.dumps(cajeros_unicos))
html = html.replace("__OPERADORES__", json.dumps(operadores_unicos))
html = html.replace("__F_MIN__", fecha_min)
html = html.replace("__F_MAX__", fecha_max)

with open("dashboard_sip.html", "w", encoding="utf-8") as f:
    f.write(html)
print(f"Dashboard HTML guardado: dashboard_sip.html ({len(html)/1024:.1f} KB)")
