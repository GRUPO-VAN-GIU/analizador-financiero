#outliers.py
import numpy as np

def identificar_outliers_zscore(datos, umbral=3):
    """Identificar valores atípicos usando puntuaciones Z"""
    media = np.mean(datos)
    std = np.std(datos, ddof=1)
    z_scores = np.abs((datos - media) / std)
    outliers = np.where(z_scores > umbral)[0]
    flags = z_scores > umbral
    
    return {
        'indices': outliers,
        'cantidad': len(outliers),
        'flags_booleanos': flags,
        'z_scores': z_scores
    }

def identificar_outliers_iqr(datos):
    """Identificar valores atípicos usando rango intercuartílico (IQR)"""
    q1 = np.percentile(datos, 25)
    q3 = np.percentile(datos, 75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    
    outliers = np.where((datos < lower_bound) | (datos > upper_bound))[0]
    flags = (datos < lower_bound) | (datos > upper_bound)
    
    return {
        'indices': outliers,
        'cantidad': len(outliers),
        'flags_booleanos': flags,
        'limites': {'inferior': lower_bound, 'superior': upper_bound}
    }

def detectar_todos_outliers(datos):
    """Detectar outliers con ambos métodos"""
    zscore_result = identificar_outliers_zscore(datos)
    iqr_result = identificar_outliers_iqr(datos)
    
    return {
        'zscore': zscore_result,
        'iqr': iqr_result
    }