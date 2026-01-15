#normality.py
import numpy as np
from scipy import stats

def prueba_shapiro(datos):
    """Prueba de Shapiro-Wilk para normalidad"""
    # Limitar tamaño por restricción de Shapiro-Wilk
    datos_limitados = datos[:5000] if len(datos) > 5000 else datos
    estadistico, p_valor = stats.shapiro(datos_limitados)
    
    return {
        'estadistico': estadistico,
        'p_valor': p_valor,
        'rechaza_normalidad': p_valor < 0.05
    }

def prueba_kolmogorov_smirnov(datos):
    """Prueba de Kolmogorov-Smirnov para normalidad"""
    media = np.mean(datos)
    std = np.std(datos, ddof=1)
    estadistico, p_valor = stats.kstest(datos, 'norm', args=(media, std))
    
    return {
        'estadistico': estadistico,
        'p_valor': p_valor,
        'rechaza_normalidad': p_valor < 0.05
    }

def prueba_jarque_bera(datos):
    """Prueba de Jarque-Bera para normalidad"""
    estadistico, p_valor = stats.jarque_bera(datos)
    
    return {
        'estadistico': estadistico,
        'p_valor': p_valor,
        'rechaza_normalidad': p_valor < 0.05
    }

def prueba_anderson_darling(datos):
    """Prueba de Anderson-Darling para normalidad"""
    result = stats.anderson(datos, dist='norm')
    
    return {
        'estadistico': result.statistic,
        'valores_criticos': result.critical_values,
        'significancias': result.significance_level
    }

def todas_pruebas_normalidad(datos):
    """Realizar todas las pruebas de normalidad"""
    return {
        'shapiro': prueba_shapiro(datos),
        'kolmogorov_smirnov': prueba_kolmogorov_smirnov(datos),
        'jarque_bera': prueba_jarque_bera(datos),
        'anderson_darling': prueba_anderson_darling(datos)
    }