# complementos-telematica

Diego Parra Soler · Complementos de Telemática (Máster MUIT, Universidad de Granada)

## Qué hace el script

`subred.py` es una calculadora de subred. Pide una dirección IPv4 con su prefijo y muestra la máscara en formato decimal, la dirección de red, la dirección de broadcast y el número de equipos que caben en esa red. Si lo que se escribe no es una dirección válida, avisa del error.

Por ejemplo, con `192.168.100.37/22` muestra:

```
Máscara: 255.255.252.0
Dirección de red: 192.168.100.0
Dirección de broadcast: 192.168.103.255
Número de equipos: 1022
```

## Cómo se ejecuta

Hace falta Python 3; no usa librerías externas, solo el módulo `ipaddress`, que viene con Python. Desde la carpeta del repositorio:

```
python subred.py
```

y se escribe la dirección cuando la pide.

## Cómo lo hice con Copilot

Lo generé con el chat de GitHub Copilot en VS Code con este prompt:

> Crea un script sencillo en Python llamado subred.py que pida al usuario una dirección IP con su prefijo, por ejemplo 192.168.100.37/22, y muestre la máscara en formato decimal, la dirección de red, la dirección de broadcast y el número de equipos que caben.

Lo ejecuté con varias direcciones (un /22, un /30 y un texto que no es una IP) y comprobé los resultados a mano con el método del bloque.
