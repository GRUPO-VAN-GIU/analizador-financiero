#visuals.py
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy import stats
import pandas as pd

def graficar_histograma(datos, titulo="Histograma"):
    """Gráfico de histograma con curva normal superpuesta"""
    plt.figure(figsize=(10, 6))
    plt.hist(datos, bins=50, density=True, alpha=0.7, color='skyblue', edgecolor='black')
    
    # Curva normal teórica
    x_norm = np.linspace(datos.min(), datos.max(), 100)
    y_norm = stats.norm.pdf(x_norm, np.mean(datos), np.std(datos, ddof=1))
    plt.plot(x_norm, y_norm, 'r-', linewidth=2, label='Distribución Normal Teórica')
    
    plt.title(titulo)
    plt.xlabel('Valor')
    plt.ylabel('Densidad')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def graficar_boxplot(datos, titulo="Diagrama de Caja"):
    """Gráfico de caja (box plot)"""
    plt.figure(figsize=(8, 6))
    box_plot = plt.boxplot(datos, patch_artist=True)
    box_plot['boxes'][0].set_facecolor('lightcoral')
    plt.title(titulo)
    plt.ylabel('Valor')
    plt.grid(True, alpha=0.3)
    plt.show()

def graficar_qq_plot(datos, titulo="Gráfico Q-Q"):
    """Gráfico Q-Q para comparar con distribución normal"""
    plt.figure(figsize=(8, 6))
    stats.probplot(datos, dist="norm", plot=plt)
    plt.title(titulo)
    plt.grid(True, alpha=0.3)
    plt.show()

def graficar_series_temporales(datos, fechas=None, titulo="Serie Temporal"):
    """Gráfico de serie temporal"""
    plt.figure(figsize=(12, 6))
    
    if fechas is not None:
        plt.plot(fechas, datos, linewidth=0.8, alpha=0.7)
    else:
        plt.plot(datos, linewidth=0.8, alpha=0.7)
    
    plt.axhline(y=0, color='red', linestyle='--', alpha=0.5)
    plt.title(titulo)
    plt.xlabel('Tiempo')
    plt.ylabel('Valor')
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def graficar_densidad(datos, titulo="Gráfico de Densidad"):
    """Gráfico de densidad"""
    plt.figure(figsize=(10, 6))
    plt.hist(datos, bins=50, density=True, alpha=0.7, color='lightgreen', edgecolor='black')
    
    x_norm = np.linspace(datos.min(), datos.max(), 100)
    y_norm = stats.norm.pdf(x_norm, np.mean(datos), np.std(datos, ddof=1))
    plt.plot(x_norm, y_norm, 'r-', linewidth=2, label='Distribución Normal')
    
    plt.title(titulo)
    plt.xlabel('Valor')
    plt.ylabel('Densidad')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def graficar_todo(datos, fechas=None):
    """Gráfico combinado con todos los visualizadores"""
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Análisis Visual Completo', fontsize=16, fontweight='bold')
    
    # Histograma
    axes[0, 0].hist(datos, bins=50, density=True, alpha=0.7, color='skyblue', edgecolor='black')
    x_norm = np.linspace(datos.min(), datos.max(), 100)
    y_norm = stats.norm.pdf(x_norm, np.mean(datos), np.std(datos, ddof=1))
    axes[0, 0].plot(x_norm, y_norm, 'r-', linewidth=2, label='Normal')
    axes[0, 0].set_title('Histograma')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Box plot
    box_plot = axes[0, 1].boxplot(datos, patch_artist=True)
    box_plot['boxes'][0].set_facecolor('lightcoral')
    axes[0, 1].set_title('Box Plot')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Q-Q plot
    stats.probplot(datos, dist="norm", plot=axes[0, 2])
    axes[0, 2].set_title('Q-Q Plot')
    axes[0, 2].grid(True, alpha=0.3)
    
    # Serie temporal
    if fechas is not None:
        axes[1, 0].plot(fechas, datos, linewidth=0.8, alpha=0.7)
    else:
        axes[1, 0].plot(datos, linewidth=0.8, alpha=0.7)
    axes[1, 0].axhline(y=0, color='red', linestyle='--', alpha=0.5)
    axes[1, 0].set_title('Serie Temporal')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Densidad
    axes[1, 1].hist(datos, bins=50, density=True, alpha=0.7, color='lightgreen', edgecolor='black')
    axes[1, 1].plot(x_norm, y_norm, 'r-', linewidth=2, label='Normal')
    axes[1, 1].set_title('Densidad')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    # Volatilidad móvil (si son rendimientos)
    if len(datos) > 30:
        rolling_vol = pd.Series(datos).rolling(window=30).std()
        axes[1, 2].plot(rolling_vol.index, rolling_vol.values, linewidth=1.5, color='purple')
        axes[1, 2].set_title('Volatilidad Móvil (30 días)')
        axes[1, 2].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()