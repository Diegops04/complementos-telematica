import ipaddress


try:
    interfaz = ipaddress.IPv4Interface(input("Introduce una dirección IPv4 con prefijo (ej. 192.168.100.37/22): "))
    red = interfaz.network

    equipos = 2 ** (red.max_prefixlen - red.prefixlen)
    if red.prefixlen < red.max_prefixlen - 1:
        equipos -= 2

    print(f"Máscara: {red.netmask}")
    print(f"Dirección de red: {red.network_address}")
    print(f"Dirección de broadcast: {red.broadcast_address}")
    print(f"Primera IP utilizable: {red.network_address + 1}")
    print(f"Última IP utilizable: {red.broadcast_address - 1}")
    print(f"Número de equipos: {equipos}")
except ValueError as error:
    print(f"Dirección IP no válida: {error}")
