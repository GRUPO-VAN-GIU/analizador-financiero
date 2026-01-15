#confidence.py
import numpy as np
from scipy import stats

def intervalo_confianza_media(datos, nivel_confianza=0.95):
    """Calcular intervalo de confianza para la media"""
    alpha = 1 - nivel_confianza
    t_valor = stats.t.ppf(1 - alpha/2, df=len(datos)-1)
    error_std = np.std(datos, ddof=1) / np.sqrt(len(datos))
    
    media = np.mean(datos)
    limite_inferior = media - t_valor * error_std
    limite_superior = media + t_valor * error_std
    
    return {
        'media': media,
        'error_estandar': error_std,
        'limite_inferior': limite_inferior,
        'limite_superior': limite_superior,
        'nivel_confianza': nivel_confianza,
        't_valor': t_valor
    }

def intervalo_confianza_proporcion(datos_binarios, nivel_confianza=0.95):
    """Calcular intervalo de confianza para proporciones"""
    n = len(datos_binarios)
    p = np.mean(datos_binarios)
    alpha = 1 - nivel_confianza
    z_valor = stats.norm.ppf(1 - alpha/2)
    
    error_std = np.sqrt((p * (1 - p)) / n)
    limite_inferior = p - z_valor * error_std
    limite_superior = p + z_valor * error_std
    
    return {
        'proporcion': p,
        'error_estandar': error_std,
        'limite_inferior': limite_inferior,
        'limite_superior': limite_superior,
        'nivel_confianza': nivel_confianza
    }