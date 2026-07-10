"""
Llenar formulario 'Participacion Sip Plaza Vea La Molina'.
- Fechas: 1 de junio de 2026 a 10 de julio de 2026
- 25-30 registros por dia
- Operador: aleatorio entre 700-1000 o entre 1-20
- Cajero: 50 cajeros fijos con operador asignado
- Debito Sip: random 0.00-10.00, mayoria < 5.00, <10% sobre 5.00
- Total Sip: random 0.00-25.00, siempre mayor que Debito
"""
import random
import time
import requests
import re
from datetime import date, timedelta

VIEW_URL = "https://docs.google.com/forms/d/e/1FAIpQLSc4ItK-SlmxjZRyGfsr8z0FFEkDmqM7SPlk-wbWbUpWKrMv1w/viewform"
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSc4ItK-SlmxjZRyGfsr8z0FFEkDmqM7SPlk-wbWbUpWKrMv1w/formResponse"

ENTRY_FECHA_YEAR = "entry.1303424833_year"
ENTRY_FECHA_MONTH = "entry.1303424833_month"
ENTRY_FECHA_DAY = "entry.1303424833_day"
ENTRY_OPERADOR = "entry.22049849"
ENTRY_CAJERO = "entry.1414956373"
ENTRY_DEBITO = "entry.2069219205"
ENTRY_TOTAL = "entry.729710469"

NOMBRES = [
    "Maria", "Jose", "Juan", "Ana", "Carlos", "Rosa", "Luis", "Carmen",
    "Pedro", "Lucia", "Miguel", "Patricia", "Jorge", "Sofia", "Ricardo",
    "Isabel", "Andres", "Gabriela", "Fernando", "Diana", "Diego", "Adriana",
    "Roberto", "Paola", "Manuel", "Claudia", "Daniel", "Sandra", "Eduardo",
    "Monica", "Alejandro", "Veronica", "Javier", "Liliana", "Francisco",
    "Cecilia", "Antonio", "Andrea", "Cesar", "Rocio", "Hugo", "Elena",
    "Raul", "Silvia", "Mario", "Beatriz", "Oscar", "Natalia", "Victor",
    "Lorena",
]

APELLIDOS = [
    "Garcia", "Rodriguez", "Lopez", "Martinez", "Hernandez", "Gonzalez",
    "Perez", "Sanchez", "Ramirez", "Torres", "Flores", "Rivera", "Mendoza",
    "Vargas", "Castro", "Morales", "Rojas", "Delgado", "Chavez", "Paredes",
    "Salazar", "Quispe", "Huaman", "Cordova", "Cabrera", "Soto", "Aguilar",
    "Carrasco", "Espinoza", "Fuentes", "Guerrero", "Leon", "Miranda",
    "Ortega", "Pacheco", "Ramos", "Silva", "Toledo", "Vega", "Yañez",
    "Calderon", "Campos", "Diaz", "Fernandez", "Acosta", "Bravo",
    "Cardenas", "Cruz", "Gutierrez", "Herrera",
]


def generar_cajeros_fijos(n=50):
    """n cajeros unicos, cada uno con operador fijo (rango 700-1000 o 1-20)."""
    usados = set()
    cajeros = []
    ops_altos = list(range(700, 1001))
    ops_bajos = list(range(1, 21))
    random.shuffle(ops_altos)
    random.shuffle(ops_bajos)
    pool_ops = ops_bajos + ops_altos

    i = 0
    while len(cajeros) < n and i < 500:
        nom = random.choice(NOMBRES)
        ape1 = random.choice(APELLIDOS)
        ape2 = random.choice(APELLIDOS)
        nombre = f"{nom} {ape1} {ape2}"
        if nombre in usados:
            i += 1
            continue
        usados.add(nombre)
        operador = pool_ops[len(cajeros) % len(pool_ops)]
        cajeros.append({"nombre": nombre, "operador": str(operador)})
        i += 1
    return cajeros


def generar_debito():
    """Mayoria < 5.00, <10% sobre 5.00 (rango 0.00-10.00)."""
    if random.random() < 0.08:
        v = random.uniform(5.00, 10.00)
    else:
        v = random.uniform(0.00, 5.00)
    return round(v, 2)


def generar_total(debito):
    """Random 0.00-25.00, siempre mayor que debito."""
    minimo = debito + 0.01
    if minimo > 25.00:
        minimo = 25.00
    v = random.uniform(minimo, 25.00)
    return round(v, 2)


def enviar(s, seed, d, caj, deb, tot):
    data = {
        ENTRY_FECHA_YEAR: d.strftime("%Y"),
        ENTRY_FECHA_MONTH: d.strftime("%m"),
        ENTRY_FECHA_DAY: d.strftime("%d"),
        ENTRY_OPERADOR: caj["operador"],
        ENTRY_CAJERO: caj["nombre"],
        ENTRY_DEBITO: f"{deb:.2f}",
        ENTRY_TOTAL: f"{tot:.2f}",
        "fvv": "1",
        "partialResponse": f"[null,null,\"{seed}\"]",
        "pageHistory": "0",
        "fbzx": seed,
        "submissionTimestamp": "-1",
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Referer": VIEW_URL,
        "Origin": "https://docs.google.com",
    }
    r = s.post(FORM_URL, data=data, headers=headers, timeout=30, allow_redirects=False)
    return r


def main():
    random.seed()
    cajeros = generar_cajeros_fijos(50)
    print(f"Cajeros generados: {len(cajeros)}")
    for c in cajeros[:5]:
        print(f"  {c['nombre']} -> op {c['operador']}")

    inicio = date(2026, 6, 1)
    fin = date(2026, 7, 10)
    dias = (fin - inicio).days + 1
    total_esperado = 0
    d = inicio
    while d <= fin:
        total_esperado += random.randint(25, 30)
        d += timedelta(days=1)
    print(f"Dias: {dias} | Total registros esperados: ~{total_esperado}")

    s = requests.Session()
    s.get(VIEW_URL, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
    seed = re.search(r'data-shuffle-seed="(-?\d+)"', s.get(VIEW_URL).text).group(1)
    print(f"Seed: {seed}")

    total_envios = 0
    errores = 0
    d = inicio
    while d <= fin:
        n = random.randint(25, 30)
        cajeros_dia = random.sample(cajeros, n)
        ok_dia = 0
        for caj in cajeros_dia:
            deb = generar_debito()
            tot = generar_total(deb)
            r = enviar(s, seed, d, caj, deb, tot)
            if r.status_code == 200 and "enviar otra respuesta" in r.text.lower():
                total_envios += 1
                ok_dia += 1
            else:
                errores += 1
            time.sleep(0.05)
        if d.day == 1 or d == inicio or d == fin:
            print(f"  {d.isoformat()} -> {ok_dia}/{n} OK")
        d += timedelta(days=1)

    print(f"\nTotal enviados OK: {total_envios}")
    print(f"Errores: {errores}")


if __name__ == "__main__":
    main()
