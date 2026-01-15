#stats_descriptive.py
import pandas as pd
import numpy as np

def calcular_estadisticos_basicos(datos):
    """
    Calcular estadísticos básicos descriptivos para series financieras
    
    Args:
        datos (pd.Series or np.array): Serie de datos financieros (precios, retornos, etc.)
    
    Returns:
        dict: Diccionario con estadísticos descriptivos
    """
    if len(datos) == 0:
        raise ValueError("La serie de datos está vacía")
    
    stats_basicos = {
        'media': float(np.mean(datos)),
        'mediana': float(np.median(datos)),
        'varianza': float(np.var(datos, ddof=1)),
        'desviacion_estandar': float(np.std(datos, ddof=1)),
        'coeficiente_variacion': float(np.std(datos, ddof=1) / abs(np.mean(datos))) if np.mean(datos) != 0 else np.inf,
        'minimo': float(np.min(datos)),
        'maximo': float(np.max(datos)),
        'rango': float(np.max(datos) - np.min(datos)),
        'cuenta': int(len(datos)),
        'percentil_5': float(np.percentile(datos, 5)),
        'percentil_95': float(np.percentile(datos, 95))
    }
    
    return stats_basicos

def calcular_cuartiles(datos):
    """
    Calcular cuartiles de la distribución
    
    Args:
        datos (pd.Series or np.array): Serie de datos financieros
    
    Returns:
        dict: Diccionario con cuartiles
    """
    if len(datos) == 0:
        raise ValueError("La serie de datos está vacía")
        
    cuartiles = {}
    for i in [25, 50, 75]:
        cuartiles[f'q{i}'] = float(np.percentile(datos, i))
    
    return cuartiles

def resumen_descriptivo(datos):
    """
    Resumen completo de estadísticos descriptivos
    
    Args:
        datos (pd.Series or np.array): Serie de datos financieros
    
    Returns:
        dict: Diccionario con todos los estadísticos descriptivos
    """
    stats_basicos = calcular_estadisticos_basicos(datos)
    cuartiles = calcular_cuartiles(datos)
    
    resultado = {**stats_basicos, **cuartiles}
    return resultado