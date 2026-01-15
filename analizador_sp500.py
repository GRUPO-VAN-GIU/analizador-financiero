# 📦 analizador_financiero.py (archivo principal mejorado - CORREGIDO)
import pandas as pd
import numpy as np
import yfinance as yf
import warnings
from datetime import datetime
from scipy import stats  # Esta línea estaba faltando
warnings.filterwarnings('ignore')

# Importar módulos personalizados
from stats_descriptive import resumen_descriptivo, calcular_cuartiles
from stats_shape import analizar_forma_completa
from outliers import detectar_todos_outliers
from confidence import intervalo_confianza_media
from normality import todas_pruebas_normalidad
from visuals import graficar_todo

class AnalizadorFinanciero:
    def __init__(self):
        self.data = None
        self.returns = None
        self.asset_symbol = None
        
    def descargar_datos(self, simbolo, periodo='5y'):
        """
        Descargar datos financieros para cualquier activo
        
        Args:
            simbolo (str): Símbolo del activo (por ejemplo, 'AAPL', 'MSFT', '^GSPC', etc.)
            periodo (str): Periodo de datos ('1y', '5y', 'max', etc.)
        
        Returns:
            bool: True si la descarga fue exitosa, False en caso contrario
        """
        try:
            self.asset_symbol = simbolo
            ticker = yf.Ticker(simbolo)
            self.data = ticker.history(period=periodo)
            
            if self.data.empty:
                print(f"✗ No se encontraron datos para {simbolo}")
                return False
                
            self.returns = self.data['Close'].pct_change().dropna()
            print(f"✓ Datos descargados exitosamente para {simbolo}. Periodo: {len(self.data)} días")
            return True
        except Exception as e:
            print(f"✗ Error al descargar datos para {simbolo}: {e}")
            return False
    
    def calcular_metricas_financieras(self):
        """
        Calcular métricas financieras adicionales importantes
        
        Returns:
            dict: Diccionario con métricas financieras
        """
        if self.returns is None:
            print("Primero debes descargar los datos")
            return None
            
        # Métricas financieras adicionales
        daily_volatility = np.std(self.returns)
        annual_return = np.mean(self.returns) * 252  # Suponiendo 252 días hábiles
        annual_volatility = daily_volatility * np.sqrt(252)
        
        # Ratio de Sharpe (suponiendo tasa libre de riesgo = 0)
        sharpe_ratio = annual_return / annual_volatility if annual_volatility != 0 else 0
        
        # Drawdown máximo
        cumulative_returns = (1 + self.returns).cumprod()
        running_max = cumulative_returns.expanding().max()
        drawdown = (cumulative_returns - running_max) / running_max
        max_drawdown = drawdown.min()
        
        # Valor en riesgo (VaR) al 5%
        var_5 = np.percentile(self.returns, 5)
        
        # Ratio de Sortino (similar a Sharpe pero solo penaliza rendimientos negativos)
        negative_returns = self.returns[self.returns < 0]
        downside_deviation = np.std(negative_returns) * np.sqrt(252) if len(negative_returns) > 0 else 0
        sortino_ratio = annual_return / downside_deviation if downside_deviation != 0 else 0
        
        return {
            'volatilidad_diaria': daily_volatility,
            'retorno_anualizado': annual_return,
            'volatilidad_anualizada': annual_volatility,
            'ratio_sharpe': sharpe_ratio,
            'max_drawdown': max_drawdown,
            'var_5_percentil': var_5,
            'ratio_sortino': sortino_ratio,
            'skewness_retornos': stats.skew(self.returns),
            'kurtosis_retornos': stats.kurtosis(self.returns)
        }
    
    def analisis_completo(self):
        """
        Realizar análisis estadístico y financiero completo
        
        Returns:
            dict: Diccionario con todos los resultados del análisis
        """
        if self.returns is None:
            print("Primero debes descargar los datos")
            return None
            
        print("="*70)
        print(f"ANÁLISIS ESTADÍSTICO Y FINANCIERO COMPLETO - {self.asset_symbol.upper()}")
        print(f"Período de análisis: {self.data.index[0].strftime('%Y-%m-%d')} a {self.data.index[-1].strftime('%Y-%m-%d')}")
        print(f"Número de observaciones: {len(self.returns)}")
        print("="*70)
        
        # 1. Análisis descriptivo
        print("\n1. ANÁLISIS DESCRIPTIVO:")
        print("-"*40)
        stats_desc = resumen_descriptivo(self.returns)
        for key, value in stats_desc.items():
            if isinstance(value, float):
                print(f"{key:.<30} {value:>12.6f}")
            else:
                print(f"{key:.<30} {value:>12}")
        
        # 2. Métricas financieras
        print("\n2. MÉTRICAS FINANCIERAS:")
        print("-"*40)
        metricas_fina = self.calcular_metricas_financieras()
        for key, value in metricas_fina.items():
            if isinstance(value, float):
                print(f"{key:.<30} {value:>12.6f}")
        
        # 3. Forma de la distribución
        print("\n3. FORMA DE LA DISTRIBUCIÓN:")
        print("-"*40)
        forma = analizar_forma_completa(self.returns)
        for key, value in forma.items():
            if key != 'z_scores':  # No imprimir todo el array de z-scores
                if isinstance(value, float):
                    print(f"{key:.<30} {value:>12.6f}")
        
        # 4. Outliers
        print("\n4. DETECCIÓN DE OUTLIERS:")
        print("-"*40)
        outliers = detectar_todos_outliers(self.returns)
        for metodo, resultados in outliers.items():
            print(f"{metodo.upper():.<30} {resultados['cantidad']:>12} outliers detectados")
        
        # 5. Inferencia (intervalos de confianza)
        print("\n5. INTERVALOS DE CONFIANZA:")
        print("-"*40)
        ic = intervalo_confianza_media(self.returns)
        print(f"{'Media':.<30} {ic['media']:.6f}")
        print(f"{'Intervalo 95%':.<30} [{ic['limite_inferior']:.6f}, {ic['limite_superior']:.6f}]")
        
        # 6. Pruebas de normalidad
        print("\n6. PRUEBAS DE NORMALIDAD:")
        print("-"*40)
        pruebas = todas_pruebas_normalidad(self.returns)
        for test_name, results in pruebas.items():
            if 'p_valor' in results:
                print(f"{test_name.upper():.<30} p-valor = {results['p_valor']:.6f}")
                print(f"{'':<30} {'Rechaza' if results['rechaza_normalidad'] else 'No rechaza'} normalidad")
        
        return {
            'descriptivo': stats_desc,
            'metricas_financieras': metricas_fina,
            'forma': forma,
            'outliers': outliers,
            'confianza': ic,
            'normalidad': pruebas
        }
    
    def visualizar_resultados(self):
        """Visualizar análisis completo"""
        if self.returns is None:
            print("Primero debes descargar los datos")
            return
            
        print(f"\nGenerando visualizaciones para {self.asset_symbol}...")
        graficar_todo(self.returns, self.returns.index)
    
    def exportar_resultados(self, filename=None):
        """
        Exportar resultados del análisis a archivo CSV
        
        Args:
            filename (str): Nombre del archivo (opcional)
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"analisis_{self.asset_symbol}_{timestamp}.csv"
        
        # Obtener todos los resultados
        resultados = self.analisis_completo()
        
        # Convertir a DataFrame y exportar
        data_to_export = {}
        
        # Aplanar diccionarios anidados
        for category, values in resultados.items():
            if isinstance(values, dict):
                for key, value in values.items():
                    if isinstance(value, dict):
                        for sub_key, sub_value in value.items():
                            data_to_export[f"{category}_{key}_{sub_key}"] = sub_value
                    else:
                        data_to_export[f"{category}_{key}"] = value
            else:
                data_to_export[category] = values
        
        df_export = pd.DataFrame([data_to_export])
        df_export.to_csv(filename, index=False)
        print(f"✓ Resultados exportados a {filename}")

def main():
    # Crear instancia del analizador
    analizador = AnalizadorFinanciero()
    
    # Lista de activos para analizar
    activos = ['^GSPC', 'AAPL', 'MSFT', 'GOOGL']  # S&P 500, Apple, Microsoft, Google
    
    for activo in activos:
        print(f"\n{'='*50}")
        print(f"ANALIZANDO ACTIVO: {activo}")
        print(f"{'='*50}")
        
        # Descargar datos
        if analizador.descargar_datos(activo, periodo='5y'):
            # Realizar análisis completo
            resultados = analizador.analisis_completo()
            
            # Opcional: Visualizar resultados (comenta esta línea si no quieres gráficos)
            # analizador.visualizar_resultados()
            
            # Exportar resultados
            analizador.exportar_resultados()
            
            print(f"\n✓ Análisis completado para {activo}")
        else:
            print(f"✗ Error al analizar {activo}")

if __name__ == "__main__":
    main()