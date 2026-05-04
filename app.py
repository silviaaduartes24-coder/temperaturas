import streamlit as st

# Función para realizar las conversiones
def convertir_temperatura(valor, de_unidad, a_unidad):
    # Si las unidades son iguales, retornamos el mismo valor
    if de_unidad == a_unidad:
        return valor
    
    # Primero convertimos el valor de entrada a Celsius (como base)
    if de_unidad == "Fahrenheit (°F)":
        celsius = (valor - 32) * 5.0 / 9.0
    elif de_unidad == "Kelvin (K)":
        celsius = valor - 273.15
    else:
        celsius = valor # Ya está en Celsius
        
    # Luego convertimos de Celsius a la unidad solicitada
    if a_unidad == "Fahrenheit (°F)":
        return (celsius * 9.0 / 5.0) + 32
    elif a_unidad == "Kelvin (K)":
        return celsius + 273.15
    else:
        return celsius # Ya está en Celsius

# Configuración de la página
st.set_page_config(page_title="Conversor de Temperatura", page_icon="🌡️")

# Título y descripción
st.title("🌡️ Conversor de Temperatura")
st.markdown("Esta aplicación permite convertir temperaturas entre grados **Celsius**, **Fahrenheit** y **Kelvin**.")
st.divider()

# Lista de unidades disponibles
unidades = ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"]

# Crear columnas para el diseño de la interfaz
col1, col2 = st.columns(2)

with col1:
    # Campo para ingresar el valor numérico
    valor_input = st.number_input("Ingresa la temperatura:", value=0.0, format="%.2f")
    # Selector de la unidad de origen
    unidad_origen = st.selectbox("Convertir de:", unidades, index=0)

with col2:
    # Espacio vacío para alinear visualmente
    st.write("") 
    st.write("")
    # Selector de la unidad de destino
    unidad_destino = st.selectbox("Convertir a:", unidades, index=1)

# Botón para ejecutar la conversión (aunque Streamlit es reactivo, un botón mejora la UX en formularios)
if st.button("Convertir", type="primary"):
    # Llamamos a la función de conversión
    resultado = convertir_temperatura(valor_input, unidad_origen, unidad_destino)
    
    # Mostramos el resultado con un cuadro de éxito
    st.success(f"### {valor_input} {unidad_origen} equivale a **{resultado:.2f} {unidad_destino}**")