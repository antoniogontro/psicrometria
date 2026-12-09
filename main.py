from funciones import propiedades

temperatura = float(input('Temperatura de bulbo seco: '))
humedad_relativa = float(input('Humedad relativa (%): '))/100
caudal = float(input('Caudal (m\u00B3/s): '))

prop = propiedades(t = temperatura, hr = humedad_relativa, q = caudal)
print('\n')
print(f'Temperatura de bulbo seco: {prop.interpolacion()[0]}')
print(f'Presión de saturación: {prop.interpolacion()[1]}')
print(f'Entalpía del líquido saturado (kj/kg) : {prop.interpolacion()[2]}')
print(f'Entalpía del vapor saturado (kj/kg) : {round(prop.interpolacion()[3], 2)}')
print('\n')
print(f'Humedad absoluta (g de agua/kg de aire seco): {round(prop.humedad_absoluta()*1000, 3)}')
print(f'Entalpía total (kj/kg): {round(prop.entalpia(), 2)}')
print(f'Flujo másico (kg/s): {round(prop.flujo_masico(), 3)}')
print(f'Volumen específico (m\u00B3/kg): {round(prop.volumen_esp(), 3)}')
