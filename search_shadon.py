
import shodan
from collections import defaultdict

API_KEY = "iMxug5TAPF05ji4vA4FL3hudtgVzZKjT"
api = shodan.Shodan(API_KEY)

# Consulta dirigida a Guatemala
query = 'country:"GT" city:"Guatemala"'
resultados = api.search(query)

print(f"Total de resultados: {resultados['total']}")

# Resumen
ips = set()
puertos = defaultdict(set)

for servicio in resultados['matches']:
    ip = servicio['ip_str']
    puerto = servicio['port']

    ips.add(ip)
    puertos[puerto].add(ip)

    print(f"IP: {ip}, Puerto: {puerto}, Servicio: {servicio.get('product', 'N/A')}")

print("\nResumen:")
print(f"Total de direcciones IP identificadas: {len(ips)}")
for puerto, lista_ips in puertos.items():
    print(f"Puerto {puerto}: {len(lista_ips)} IPs")


print("\nCarnet:   1990-19-23607")
print("Nombre:   William Abelardo Satz Montoya")
print("Curso:    Seguridad y Auditoria de Sistemas")
print("Sección:  'B'")