import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px

# Configuración de la página
st.set_page_config(
    page_title="Analizador Financiero",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("📊 Analizador Financiero Interactivo")
st.markdown("---")

# Sidebar para selección de activos
with st.sidebar:
    st.header("🔍 Parámetros de Análisis")
    
    # Selección de activos
    activos_disponibles = {
        "S&P 500": "^GSPC",
        "Apple": "AAPL",
        "Microsoft": "MSFT", 
        "Google": "GOOGL",
        "Bitcoin": "BTC-USD",
        "Ethereum": "ETH-USD",
        "Tesla": "TSLA",
        "Amazon": "AMZN"
    }
    
    seleccionados = st.multiselect(
        "Selecciona activos para analizar:",
        options=list(activos_disponibles.keys()),
        default=["S&P 500"]
    )
    
    # Período de análisis
    periodo = st.select_slider(
        "Selecciona el período:",
        options=['1mo', '3mo', '6mo', '1y', '2y', '5y', '10y'],
        value='5y'
    )

@st.cache_data
def descargar_datos(simbolos, periodo):
    """Descargar datos de múltiples activos"""
    datos = {}
    for nombre, simbolo in simbolos.items():
        try:
            ticker = yf.Ticker(simbolo)
            data = ticker.history(period=periodo)
            if not data.empty:
                datos[nombre] = {
                    'precio': data['Close'],
                    'retorno': data['Close'].pct_change().dropna(),
                    'info': ticker.info
                }
        except:
            continue
    return datos

def calcular_metricas(datos_activo):
    """Calcular métricas financieras"""
    retornos = datos_activo['retorno']
    
    if len(retornos) == 0:
        return None
    
    daily_vol = np.std(retornos)
    annual_return = np.mean(retornos) * 252
    annual_vol = daily_vol * np.sqrt(252)
    sharpe = annual_return / annual_vol if annual_vol != 0 else 0
    
    # Drawdown
    cumulative = (1 + retornos).cumprod()
    running_max = cumulative.expanding().max()
    drawdown = (cumulative - running_max) / running_max
    max_dd = drawdown.min()
    
    # Métricas estadísticas
    skewness = retornos.skew() if len(retornos) > 0 else 0
    kurtosis = retornos.kurtosis() if len(retornos) > 0 else 0
    
    return {
        'retorno_anual': annual_return,
        'volatilidad_anual': annual_vol,
        'sharpe': sharpe,
        'max_drawdown': max_dd,
        'skewness': skewness,
        'kurtosis': kurtosis,
        'var_5': np.percentile(retornos.dropna(), 5) if len(retornos.dropna()) > 0 else 0
    }

def mostrar_metricas(metricas, nombre_activo):
    """Mostrar métricas en formato amigable"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            f"Retorno Anual ({nombre_activo})",
            f"{metricas['retorno_anual']:.2%}",
            delta=f"{metricas['retorno_anual']:.2%}" if metricas['retorno_anual'] > 0 else f"{metricas['retorno_anual']:.2%}"
        )
    
    with col2:
        st.metric(
            f"Volatilidad ({nombre_activo})",
            f"{metricas['volatilidad_anual']:.2%}",
            help="Riesgo medido por desviación estándar"
        )
    
    with col3:
        st.metric(
            f"Ratio Sharpe ({nombre_activo})",
            f"{metricas['sharpe']:.2f}",
            help="Rendimiento ajustado por riesgo"
        )
    
    with col4:
        st.metric(
            f"Max Drawdown ({nombre_activo})",
            f"{metricas['max_drawdown']:.2%}",
            help="Pérdida máxima desde un pico"
        )

# Descargar datos
simbolos_seleccionados = {k: v for k, v in activos_disponibles.items() if k in seleccionados}
datos = descargar_datos(simbolos_seleccionados, periodo)

if not datos:
    st.error("No se pudieron descargar datos para los activos seleccionados")
    st.stop()

# Mostrar métricas principales
st.subheader("📈 Métricas Principales")
for nombre, data in datos.items():
    metricas = calcular_metricas(data)
    if metricas:
        mostrar_metricas(metricas, nombre)
        st.markdown("---")

# Comparación de rendimientos
st.subheader("💰 Comparación de Rendimientos Acumulados")
if len(datos) > 1:
    fig_comp = go.Figure()
    
    for nombre, data in datos.items():
        precio = data['precio']
        retorno_acumulado = (precio / precio.iloc[0] - 1)
        fig_comp.add_trace(go.Scatter(
            x=retorno_acumulado.index,
            y=retorno_acumulado,
            mode='lines',
            name=nombre,
            line=dict(width=2)
        ))
    
    fig_comp.update_layout(
        title="Rendimientos Acumulados",
        xaxis_title="Fecha",
        yaxis_title="Rendimiento Acumulado",
        hovermode='x unified'
    )
    st.plotly_chart(fig_comp, use_container_width=True)

# Detalles por activo
st.subheader("📋 Detalle por Activo")
for nombre, data in datos.items():
    with st.expander(f"Detalles de {nombre}", expanded=True):
        metricas = calcular_metricas(data)
        
        if metricas:
            # Métricas adicionales
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.write("**Riesgo vs Retorno**")
                st.write(f"• Volatilidad: {metricas['volatilidad_anual']:.2%}")
                st.write(f"• Retorno: {metricas['retorno_anual']:.2%}")
                st.write(f"• Sharpe: {metricas['sharpe']:.2f}")
            
            with col2:
                st.write("**Riesgo Estadístico**")
                st.write(f"• Skewness: {metricas['skewness']:.2f}")
                st.write(f"• Kurtosis: {metricas['kurtosis']:.2f}")
                st.write(f"• VaR 5%: {metricas['var_5']:.2%}")
            
            with col3:
                st.write("**Riesgo Máximo**")
                st.write(f"• Max Drawdown: {metricas['max_drawdown']:.2%}")
                
                # Clasificación simple
                if metricas['volatilidad_anual'] > 0.3:
                    riesgo = "Alto"
                elif metricas['volatilidad_anual'] > 0.2:
                    riesgo = "Moderado"
                else:
                    riesgo = "Bajo"
                
                st.write(f"• Nivel de Riesgo: {riesgo}")

# Distribución de retornos
st.subheader("📊 Distribución de Retornos")
for nombre, data in datos.items():
    with st.container():
        st.write(f"**{nombre}**")
        retornos = data['retorno'].dropna()
        
        if len(retornos) > 0:
            fig_dist = px.histogram(
                x=retornos,
                nbins=50,
                title=f"Distribución de Retornos - {nombre}",
                labels={'x': 'Retorno Diario', 'y': 'Frecuencia'}
            )
            fig_dist.update_layout(showlegend=False)
            st.plotly_chart(fig_dist, use_container_width=True)

# Footer
st.markdown("---")
st.caption(f"Datos actualizados: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
st.caption("Fuente: Yahoo Finance")