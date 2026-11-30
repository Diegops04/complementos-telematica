# complementos-telematica

Diego Parra Soler · Complementos de Telemática (Máster MUIT, Universidad de Granada)

## Qué hace el script

`subred.py` es una calculadora de subred. Pide una dirección IPv4 con su prefijo y muestra la máscara en formato decimal, la dirección de red, la dirección de broadcast, la primera y la última IP que se pueden asignar a un equipo y el número de equipos que caben en esa red. Si lo que se escribe no es una dirección válida, avisa del error.

Por ejemplo, con `192.168.100.37/22` muestra:

```
Máscara: 255.255.252.0
Dirección de red: 192.168.100.0
Dirección de broadcast: 192.168.103.255
Primera IP utilizable: 192.168.100.1
Última IP utilizable: 192.168.103.254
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

Después le pregunté en el chat:

> ¿Qué es ipaddress.IPv4Interface y por qué el número de equipos se calcula con 2 elevado a algo menos 2?

`IPv4Interface` guarda a la vez la dirección del equipo y la red a la que pertenece, y de ella se saca la red con `.network`. El número de equipos es 2 elevado al número de bits que quedan para los equipos (32 menos el prefijo), menos 2, porque la primera dirección es la de la red y la última es la de broadcast, y ninguna de las dos se puede dar a un equipo. En un /22 quedan 10 bits: 2^10 = 1024 direcciones, menos 2, 1022 equipos.

El cambio respecto al código de Copilot es que ahora también muestra la primera IP utilizable (la de red más 1) y la última (la de broadcast menos 1), que son los límites del rango que se puede asignar a los equipos.
