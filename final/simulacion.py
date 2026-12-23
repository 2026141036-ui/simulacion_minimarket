import random

# producto: [precio S/, stock]
P = {"Arroz": [4.5, 150], "Gaseosa": [3.0, 180], "Leche": [4.2, 140],
     "Detergente": [8.0, 100], "Galletas": [1.5, 180]}
CAJAS, HORAS = 3, 8

t = clientes = total = espera = perdidas = 0
libre = [0] * CAJAS                      # minuto en que se desocupa cada caja
vendidos = dict.fromkeys(P, 0)

while True:
    t += random.expovariate(1 / 3)       # llega 1 cliente cada 3 min en promedio
    if t > HORAS * 60: break
    compra = 0
    for prod in random.sample(list(P), random.randint(1, 3)):
        pedido = random.randint(1, 3)
        n = min(pedido, P[prod][1])
        P[prod][1] -= n
        vendidos[prod] += n
        perdidas += pedido - n
        compra += n * P[prod][0]
    if not compra: continue              # no encontro nada
    caja = libre.index(min(libre))
    inicio = max(t, libre[caja])
    libre[caja] = inicio + random.uniform(1, 4)
    espera += inicio - t
    clientes += 1
    total += compra

print("=== MINIMARKET LA ESQUINA ===")
for prod, (precio, stock) in P.items():
    print(f"{prod:12} vendidos: {vendidos[prod]:3}   stock: {stock:3}   S/ {vendidos[prod]*precio:8.2f}")
print(f"\nClientes atendidos: {clientes}")
print(f"Ingreso total:      S/ {total:.2f}")
print(f"Ticket promedio:    S/ {total/max(clientes,1):.2f}")
print(f"Espera promedio:    {espera/max(clientes,1):.1f} min")
print(f"Unidades no vendidas por falta de stock: {perdidas}")
