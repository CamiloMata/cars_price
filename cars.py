import streamlit as st
import pandas as pd
import altair as alt

# --- 1. Configuración de la Página ---
# Usamos 'wide' para que el dashboard ocupe todo el ancho de la pantalla
st.set_page_config(
    page_title="Dashboard de Precios de Vehículos",
    layout="wide"
)

# --- 2. Carga de Datos ---
# Usamos @st.cache_data para que los datos se carguen una sola vez
@st.cache_data
def load_data(filepath):
    """
    Carga el archivo CSV y lo devuelve como un DataFrame de Pandas.
    Maneja el error si el archivo no se encuentra.
    """
    try:
        data = pd.read_csv(filepath)
        return data
    except FileNotFoundError:
        st.error(f"Error: No se encontró el archivo '{filepath}'.")
        st.warning("Por favor, asegúrate de que el archivo 'car_price_prediction_.csv' esté en el mismo directorio que tu script de Python.")
        return None

# Cargar los datos
df = load_data('car_price_prediction_.csv')

# Solo continuamos si el DataFrame se cargó correctamente
if df is not None:

    # --- 3. Título Principal ---
    st.title("🚗 Dashboard de Análisis de Precios de Vehículos")
    st.markdown("---") # Separador horizontal

    # --- 4. Datos Resumen (Métricas) ---
    st.subheader("Indicadores Clave del Conjunto de Datos")

    # Cálculos para las métricas
    avg_price = df['Price'].mean()
    avg_mileage = df['Mileage'].mean()
    total_count = len(df) # Conteo total de registros

    # Organizamos las métricas en 3 columnas
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="Precio Promedio", 
                  value=f"${avg_price:,.2f}") # Formato de moneda
    
    with col2:
        st.metric(label="Promedio de Millaje (Mileage)", 
                  value=f"{avg_mileage:,.0f} millas") # Formato de número entero
    
    with col3:
        st.metric(label="Conteo Total de Registros", 
                  value=f"{total_count:,}") # Formato de número

    st.markdown("---") # Separador

    # --- 5. Visualizaciones (Gráficos) ---
    
    # Organizamos los gráficos en una cuadrícula de 2x2
    col_graf_1, col_graf_2 = st.columns(2)

    with col_graf_1:
        # --- Gráfico 1: Pie Chart (Fuel Type vs Price) ---
        st.subheader("Distribución de Precio por Tipo de Combustible")
        
        # Preparación de datos: Suma de precios por tipo de combustible
        df_pie = df.groupby('Fuel Type')['Price'].sum().reset_index()
        # Cálculo del porcentaje para las etiquetas
        df_pie['percentage'] = (df_pie['Price'] / df_pie['Price'].sum())

        # Gráfico base
        base = alt.Chart(df_pie).encode(
           theta=alt.Theta("Price", stack=True) # Define el tamaño de cada "quesito"
        ).properties(title='Valor Total Acumulado por Tipo de Combustible')

        # Pie chart (los arcos)
        pie = base.mark_arc(outerRadius=120, innerRadius=0).encode(
            # Color basado en el tipo de combustible
            color=alt.Color("Fuel Type:N", title="Tipo de Combustible"),
            # Ordenar los quesitos de mayor a menor
            order=alt.Order("Price", sort="descending"),
            tooltip=["Fuel Type", 
                     alt.Tooltip("Price", format=',.2f', title="Suma de Precio"), 
                     alt.Tooltip("percentage", format=".1%", title="Porcentaje")]
        )

        # Etiquetas de texto (porcentaje)
        text = base.mark_text(radius=140).encode(
            text=alt.Text("percentage", format=".1%"),
            order=alt.Order("Price", sort="descending"),
            color=alt.value("black")  # Color del texto
        )

        chart_pie = pie + text
        st.altair_chart(chart_pie, use_container_width=True)

    with col_graf_2:
        # --- Gráfico 2: Barras (Condition vs Price) ---
        st.subheader("Precio Promedio por Condición del Vehículo")

        # Preparación de datos: Promedio de precio por condición, ordenado
        df_bar_condition = df.groupby('Condition')['Price'].mean().reset_index().sort_values(by='Price', ascending=False)

        # Gráfico de barras
        chart_condition = alt.Chart(df_bar_condition).mark_bar().encode(
            # Usamos sort=None para respetar el orden del DataFrame (que ya ordenamos)
            x=alt.X('Condition:N', sort=None, title='Condición'), 
            y=alt.Y('Price', title='Precio Promedio'),
            color=alt.Color('Condition:N', title="Condición"),
            tooltip=['Condition', alt.Tooltip('Price', format=',.2f', title="Precio Promedio")]
        )

        # Etiquetas de texto (el valor promedio sobre la barra)
        text_condition = chart_condition.mark_text(
            align='center',
            dy=-5,  # Desplaza el texto ligeramente hacia arriba
            color='black'
        ).encode(
            text=alt.Text('Price', format=',.2f') # Formato de moneda
        )

        # Combinamos el gráfico de barras y las etiquetas
        final_chart_condition = (chart_condition + text_condition).properties(
            title='Precio Promedio por Condición'
        )
        st.altair_chart(final_chart_condition, use_container_width=True)

    
    col_graf_3, col_graf_4 = st.columns(2)

    with col_graf_3:
        # --- Gráfico 3: Barras Horizontales (Brand vs Price) ---
        st.subheader("Precio Promedio por Marca")

        # Preparación de datos: Promedio de precio por marca, ordenado
        df_bar_brand = df.groupby('Brand')['Price'].mean().reset_index().sort_values(by='Price', ascending=False)
        # Tomamos solo el Top 10 para una visualización más limpia
        df_bar_brand_top10 = df_bar_brand.head(10)

        # Gráfico de barras horizontal
        chart_brand = alt.Chart(df_bar_brand_top10).mark_bar().encode(
            # Eje Y: Marcas (ordenadas por el DataFrame)
            y=alt.Y('Brand:N', sort=None, title='Marca'), 
            # Eje X: Precio promedio
            x=alt.X('Price', title='Precio Promedio'),
            color=alt.Color('Brand:N', title="Marca"),
            tooltip=['Brand', alt.Tooltip('Price', format=',.2f', title="Precio Promedio")]
        ).properties(
            title='Marcas por Precio Promedio'
        )
        
        st.altair_chart(chart_brand, use_container_width=True)

    with col_graf_4:
        # --- Gráfico 4: Línea Temporal (Year, Transmission, Price) ---
        st.subheader("Evolución del Precio por Año y Transmisión")

        # Preparación de datos: Promedio de precio por año y transmisión
        df_line = df.groupby(['Year', 'Transmission'])['Price'].mean().reset_index()

        # Gráfico de líneas
        chart_line = alt.Chart(df_line).mark_line(point=True).encode(
            # Eje X: Año (tratado como Ordinal para evitar valores decimales)
            x=alt.X('Year:O', title='Año'), 
            # Eje Y: Precio promedio
            y=alt.Y('Price', title='Precio Promedio'),
            # Color: Una línea diferente por tipo de transmisión
            color=alt.Color('Transmission:N', title='Transmisión'),
            tooltip=['Year', 'Transmission', alt.Tooltip('Price', format=',.2f', title="Precio Promedio")]
        ).properties(
            title='Precio Promedio por Año y Tipo de Transmisión'
        ).interactive() # Permite hacer zoom y pan en el gráfico
        
        st.altair_chart(chart_line, use_container_width=True)

st.markdown("---") # Separador

    # --- 5.5 Gráfico Interactivo de Evolución de Precios por Marca ---
st.subheader("Análisis Interactivo de Precios por Marca y Año")
st.markdown("""
    Selecciona una o más marcas del menú desplegable para comparar 
    la evolución de su precio promedio a lo largo del tiempo.
    """)

    # Preparación de datos: Promedio de precio por año y marca
df_line_brand = df.groupby(['Year', 'Brand'])['Price'].mean().reset_index()

    # Obtener una lista de todas las marcas únicas
all_brands = sorted(df_line_brand['Brand'].unique())

    # Widget multiselect para que el usuario elija las marcas
    # Seleccionamos algunas marcas populares como default para que el gráfico no esté vacío
default_selection = ['BMW', 'Tesla', 'Mercedes']
    # Nos aseguramos de que solo se incluyan las marcas que SÍ están en el dataset
default_brands_to_show = [brand for brand in default_selection if brand in all_brands]

selected_brands = st.multiselect(
            'Selecciona las marcas a comparar:',
            options=all_brands,
            default=default_brands_to_show
        )

        # Filtrar el DataFrame basado en la selección del usuario
if selected_brands:
            df_filtered_brands = df_line_brand[df_line_brand['Brand'].isin(selected_brands)]

            # Gráfico de líneas
            chart_line_brand = alt.Chart(df_filtered_brands).mark_line(point=True).encode(
                # Eje X: Año (tratado como Ordinal)
                x=alt.X('Year:O', title='Año'), 
                # Eje Y: Precio promedio
                y=alt.Y('Price', title='Precio Promedio'),
                # Color: Una línea diferente por marca
                color=alt.Color('Brand:N', title='Marca'),
                tooltip=['Year', 'Brand', alt.Tooltip('Price', format=',.2f', title="Precio Promedio")]
            ).properties(
                title='Evolución del Precio Promedio por Marca y Año'
            ).interactive() # Permite hacer zoom y pan
            
            st.altair_chart(chart_line_brand, use_container_width=True)
        
elif not all_brands:
            st.warning("No se encontraron datos de marcas para graficar.")
else:
            st.info("Por favor, selecciona al menos una marca del menú superior para ver el gráfico.")

st.markdown("---") # Separador

    # --- 6. Tabla Final del Dataset ---
st.subheader("Datos Completos (Ordenados por Precio)")

    # Ordenar el DataFrame original por precio de mayor a menor
df_sorted = df.sort_values(by='Price', ascending=False)

    # Mostrar la tabla interactiva
    # st.dataframe permite ordenar y filtrar interactivamente
st.dataframe(df_sorted)