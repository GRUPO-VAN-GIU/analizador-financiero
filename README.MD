# Analizador Financiero Interactivo

Una aplicación web interactiva para análisis estadístico y financiero de activos financieros (acciones, criptomonedas, índices, etc.) construida con Python y Streamlit.

## 🚀 Características

- **Análisis estadístico completo**: Media, mediana, varianza, desviación estándar, cuartiles, coeficiente de variación
- **Medidas de forma**: Asimetría (skewness), curtosis, puntuaciones Z
- **Detección de outliers**: Método Z-score e IQR
- **Inferencia estadística**: Intervalos de confianza para la media
- **Pruebas de normalidad**: Shapiro-Wilk, Kolmogorov-Smirnov, Jarque-Bera
- **Métricas financieras**: Ratio Sharpe, Value at Risk (VaR), Drawdown, Ratio Sortino
- **Visualizaciones interactivas**: Histogramas, boxplots, QQ-plots, series temporales
- **Soporte multiactivo**: Comparación entre diferentes activos financieros
- **Exportación de resultados**: CSV con métricas completas

## 📊 Activos soportados

- **Acciones**: AAPL, MSFT, GOOGL, TSLA, AMZN, etc.
- **Índices**: ^GSPC (S&P 500), ^DJI, ^IXIC, etc.
- **Criptomonedas**: BTC-USD, ETH-USD, ADA-USD, XRP-USD, etc.
- **ETFs**: SPY, QQQ, VOO, etc.
- **Divisas y materias primas**: EUR-USD, CL=F, GC=F, etc.

## 🛠️ Tecnologías utilizadas

- **Python 3.8+**
- **Streamlit** - Framework web interactivo
- **Pandas** - Manipulación de datos
- **NumPy** - Cálculos numéricos
- **SciPy** - Estadísticas científicas
- **Plotly** - Visualizaciones interactivas
- **Yahoo Finance** - Fuente de datos financieros

## 📁 Estructura del proyecto
analizador-financiero/
├── app.py                 # Aplicación Streamlit principal
├── stats_descriptive.py   # Estadísticos descriptivos
├── stats_shape.py         # Medidas de forma
├── outliers.py           # Detección de outliers
├── confidence.py         # Intervalos de confianza
├── normality.py          # Pruebas de normalidad
├── visuals.py            # Visualizaciones
├── requirements.txt      # Dependencias
└── README.md             # Documentación

