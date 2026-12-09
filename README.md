# Propiedades del aire húmedo (psicrometría)

Programa en Python que calcula las principales propiedades de una corriente de **aire húmedo** a partir de tres datos: la temperatura de bulbo seco, la humedad relativa y el caudal volumétrico. Las propiedades del agua saturada (presión de saturación y entalpías) se obtienen por **interpolación lineal** en una tabla de vapor.

## Qué calcula

Dados `T` (°C), `HR` (%) y `Q` (m³/s):

| Magnitud | Unidades |
|----------|----------|
| Presión de saturación del agua a `T` | según la tabla (ver [Tabla de propiedades](#tabla-de-propiedades)) |
| Entalpía del líquido saturado (h<sub>f</sub>) | kJ/kg |
| Entalpía del vapor saturado (h<sub>g</sub>) | kJ/kg |
| Humedad absoluta | g de agua / kg de aire seco |
| Entalpía total del aire húmedo | kJ/kg de aire seco |
| Volumen específico | m³/kg de aire seco |
| Flujo másico de aire seco | kg/s |

## Estructura del proyecto

```
.
├── main.py          # Interfaz por consola: pide los datos e imprime resultados
├── funciones.py     # Clase `propiedades` con todos los cálculos
├── constante.py     # Constantes físicas y carga de la tabla de propiedades
└── Prop_agua.txt    # Tabla de propiedades del agua saturada (sin cabecera)
```

> `prueba.py` es un archivo de pruebas sueltas y no forma parte del programa.

## Requisitos

- Python 3.8 o superior
- [NumPy](https://numpy.org/)
- [pandas](https://pandas.pydata.org/)

```bash
pip install numpy pandas
```

## Uso

Ejecuta el programa **desde la carpeta del proyecto**, porque `Prop_agua.txt` se carga con una ruta relativa:

```bash
python main.py
```

El programa pide tres datos:

```
Temperatura de bulbo seco: 25
Humedad relativa (%): 50
Caudal (m³/s): 1
```

y devuelve:

```
Temperatura de bulbo seco: 25.0
Presión de saturación: 0.03169
Entalpía del líquido saturado (kj/kg) : 104.89
Entalpía del vapor saturado (kj/kg) : 2547.2


Humedad absoluta (g de agua/kg de aire seco): 10.014
Entalpía total (kj/kg): 50.63
Flujo másico (kg/s): 1.17
Volumen específico (m³/kg): 0.855
```

### Uso como módulo

```python
from funciones import propiedades

aire = propiedades(t=27.5, hr=0.60, q=2)   # ojo: hr en tanto por uno

aire.humedad_absoluta()   # kg de agua / kg de aire seco
aire.entalpia()           # kJ/kg de aire seco
aire.volumen_esp()        # m³/kg de aire seco
aire.flujo_masico()       # kg/s de aire seco
```

## Fundamento

Con `T` en °C, `φ` la humedad relativa en tanto por uno y `p_sat` la presión de saturación a `T`:

**Humedad absoluta**

```
w = 0.622 · φ · p_sat / (1 − φ · p_sat)
```

**Entalpía del aire húmedo** (kJ/kg de aire seco)

```
h = cp_a · T + w · (h_w + 1.82 · T)
```

**Volumen específico** (m³/kg de aire seco)

```
v = R · (T + 273) / ((1 − φ · p_sat) · P_atm)
```

**Flujo másico de aire seco**

```
m = Q / v
```

### Constantes (`constante.py`)

| Constante | Valor | Significado |
|-----------|-------|-------------|
| `CPA` | 1.005 kJ/(kg·K) | Calor específico del aire seco |
| `HW` | 2501.3 kJ/kg | Entalpía del vapor de agua a 0 °C |
| `R` | 0.286 kJ/(kg·K) | Constante del aire |
| `K` | 273 | Conversión de °C a K |
| `Pa` | 101.325 kPa | Presión atmosférica |

### Interpolación

`propiedades.interpolacion()` devuelve `[T, p_sat, h_f, h_g]`:

- Si `T` coincide con una fila de la tabla, toma los valores directamente.
- Si no, interpola linealmente cada propiedad entre las dos filas que la rodean (con `numpy.interp`).
- Si `T` queda fuera del rango de la tabla (0,01 a 340 °C), lanza un `ValueError` con un mensaje explicativo.

## Tabla de propiedades

`Prop_agua.txt` contiene las propiedades del agua saturada para temperaturas de 0,01 °C a 340 °C, con las columnas separadas por espacios y sin cabecera. El programa usa tres de ellas:

| Columna (empezando en 0) | Contenido |
|--------------------------|-----------|
| 0 | Temperatura (°C) |
| 1 | Presión de saturación |
| 6 | Entalpía del líquido saturado, h<sub>f</sub> (kJ/kg) |
| 8 | Entalpía del vapor saturado, h<sub>g</sub> (kJ/kg) |

## Limitaciones y problemas conocidos

- **Rango de temperaturas.** Solo se admiten temperaturas entre 0,01 y 340 °C. Además, por encima de 100 °C la humedad relativa y el resto de fórmulas dejan de tener sentido físico a presión atmosférica (la humedad absoluta sale desproporcionada).
- **Presión total aproximada.** En la humedad absoluta se usa `1` como presión total en el denominador, lo que equivale a suponer que `p_sat` está expresada en bar y que la presión total es de 1 bar (en lugar de 1,01325 bar). En el volumen específico se mezclan esa misma `p_sat` y `P_atm` en kPa. Los resultados son una buena aproximación, pero conviene revisarlo si se necesita más precisión.
- **Presión atmosférica fija** al nivel del mar (101,325 kPa).
- No se validan las entradas (valores no numéricos, humedad fuera de 0–100 %, caudal negativo...).
