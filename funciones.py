import constante as cons
import numpy as np

class propiedades():
    
    def __init__(self, t, hr, q, prop = cons.prop):

        self.temperatura = t
        self.humedad_relativa = hr
        self.caudal = q
        self.propiedades = prop

    def interpolacion(self):
        """Devuelve [T, p_sat, h_f, h_g] interpolando linealmente en la tabla."""

        temperaturas = self.propiedades[0].to_numpy()

        if not temperaturas[0] <= self.temperatura <= temperaturas[-1]:
            raise ValueError(
                f'La temperatura debe estar entre {temperaturas[0]} y '
                f'{temperaturas[-1]} °C (valor introducido: {self.temperatura}).'
            )

        propiedades_pto = np.zeros(4)
        propiedades_pto[0] = self.temperatura

        # Columnas de la tabla: 1 = presión de saturación, 6 = h_f, 8 = h_g
        for j, columna in enumerate((1, 6, 8), start=1):
            propiedades_pto[j] = np.interp(
                self.temperatura, temperaturas, self.propiedades[columna].to_numpy()
            )

        return propiedades_pto

    def humedad_absoluta(self):

        habs = (0.622*self.humedad_relativa*self.interpolacion()[1])/(1-(self.humedad_relativa*self.interpolacion()[1]))
        
        return habs

    def entalpia(self):

        entalpia = (cons.CPA*self.temperatura)+self.humedad_absoluta()*(cons.HW+(1.82*self.temperatura))

        return entalpia
    
    def volumen_esp(self):
        
        v = (cons.R*(self.temperatura+cons.K))/((1-(self.humedad_relativa*self.interpolacion()[1]))*cons.Pa)

        return v

    def flujo_masico(self):
        
        m = self.caudal/self.volumen_esp()

        return m
