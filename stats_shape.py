#stats_shape.py
import numpy as np
from scipy import stats

def calcular_medidas_forma(datos):
    """Calcular medidas de forma (asimetría y curtosis)"""
    asimetria = stats.skew(datos)
    curtosis = stats.kurtosis(datos)  # Esta es curtosis excesiva
    
    return {
        'asimetria': asimetria,
        'curtosis_excesiva': curtosis,
        'curtosis_absoluta': curtosis + 3  # Curtosis absoluta
    }

def calcular_puntuaciones_z(datos):
    """Calcular puntuaciones Z"""
    media = np.mean(datos)
    std = np.std(datos, ddof=1)
    z_scores = (datos - media) / std
    return z_scores

def analizar_forma_completa(datos):
    """Análisis completo de forma de la distribución"""
    medidas_forma = calcular_medidas_forma(datos)
    z_scores = calcular_puntuaciones_z(datos)

    return {
        **medidas_forma,
        'z_scores': z_scores
    }