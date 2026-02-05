'''
Yader Ibraldo Quiroga Torres - 20222020034
calculo del coeficiente de correlación de Matthews (MCC)
teoria de la informaciòn
'''

import json
import math
import requests

URL_DATOS = "https://gist.githubusercontent.com/josejbocanegra/b1873c6b7e732144355bb1627b6895ed/raw/d91df4c8093c23c41dce6292d5c1ffce0f01a68b/newDatalog.json"
datos = requests.get(URL_DATOS).json()

eventos_unicos = set()

for registro in datos:
    eventos_unicos.update(registro["events"])

def coeficiente_matthews(verdaderos_positivos,
                         verdaderos_negativos,
                         falsos_positivos,
                         falsos_negativos):
    denominador = math.sqrt(
        (verdaderos_positivos + falsos_positivos) *
        (verdaderos_positivos + falsos_negativos) *
        (verdaderos_negativos + falsos_positivos) *
        (verdaderos_negativos + falsos_negativos)
    )

    if denominador == 0:
        return 0

    return (
        verdaderos_positivos * verdaderos_negativos -
        falsos_positivos * falsos_negativos
    ) / denominador

correlaciones_eventos = []

for evento in eventos_unicos:
    verdaderos_positivos = 0
    verdaderos_negativos = 0
    falsos_positivos = 0
    falsos_negativos = 0

    for registro in datos:
        hubo_transformacion = registro["squirrel"]
        evento_ocurrio = evento in registro["events"]

        if evento_ocurrio and hubo_transformacion:
            verdaderos_positivos += 1
        elif evento_ocurrio and not hubo_transformacion:
            falsos_positivos += 1
        elif not evento_ocurrio and hubo_transformacion:
            falsos_negativos += 1
        else:
            verdaderos_negativos += 1

    correlacion = coeficiente_matthews(
        verdaderos_positivos,
        verdaderos_negativos,
        falsos_positivos,
        falsos_negativos
    )

    correlaciones_eventos.append((evento, correlacion))

correlaciones_eventos.sort(
    key=lambda x: abs(x[1]),
    reverse=True
)

print("Correlación de eventos")
print("-"   * 70)
print(f"|{'Evento':25} |Correlación{' ' * (41 - len('Correlación'))}|")
print("-"   * 70)
for evento, correlacion in correlaciones_eventos:
    if correlacion < 0:
        print(f"|{evento:25} |{correlacion}{' ' * (41 - len(str(correlacion)))}|")
    else:
        print(f"|{evento:25} |{correlacion}{' ' * (41 - len(str(correlacion)))}|")
print("-"   * 70)