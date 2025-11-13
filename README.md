# 🚗 Dashboard de Análisis de Precios de Vehículos

Este proyecto es un dashboard web interactivo construido con Streamlit, diseñado para analizar y visualizar un conjunto de datos sobre precios de vehículos. La aplicación permite a los usuarios explorar métricas clave, tendencias y relaciones entre diferentes características de los automóviles (como marca, año, condición y tipo de combustible).

##  Demo
![Demo del Dashboard](example.gif)

## 📊 Características Principales

El dashboard está organizado en varias secciones clave para facilitar el análisis:

### 1. Indicadores Clave (KPIs)
Una vista de alto nivel de las métricas más importantes del conjunto de datos:
* **Precio Promedio:** El precio medio de todos los vehículos listados.
* **Promedio de Millaje (Mileage):** El millaje medio del conjunto de datos.
* **Conteo Total de Registros:** El número total de vehículos en el análisis.

### 2. Visualizaciones Detalladas
Una cuadrícula con cuatro gráficos principales que exploran diferentes facetas de los datos:

* **Distribución de Precio por Tipo de Combustible:** Un gráfico de pastel que muestra el valor total acumulado (suma de precios) para cada tipo de combustible, con etiquetas de porcentaje.
* **Precio Promedio por Condición del Vehículo:** Un gráfico de barras que compara el precio promedio de los vehículos según su condición (p. ej., Nuevo, Usado, Reacondicionado).
* **Precio Promedio por Marca (Top 10):** Un gráfico de barras horizontales que muestra las 10 marcas con el precio promedio más alto.
* **Evolución del Precio por Año y Transmisión:** Un gráfico de líneas que traza el precio promedio a lo largo de los años, con líneas separadas para cada tipo de transmisión (Automática, Manual).

### 3. Análisis Interactivo de Marcas
Una sección dedicada que permite al usuario comparar la evolución de precios de marcas específicas a lo largo del tiempo:
* **Selector Múltiple:** Un menú desplegable donde el usuario puede seleccionar una o más marcas.
* **Gráfico de Líneas Dinámico:** La visualización se actualiza automáticamente para mostrar la tendencia de precios año tras año solo para las marcas seleccionadas.

### 4. Tabla de Datos Completa
Al final de la página, se muestra un `DataFrame` de Pandas interactivo que contiene el conjunto de datos completo, ordenado por precio de mayor a menor.

---

## 🛠️ Tecnologías Utilizadas

Este proyecto está construido con las siguientes bibliotecas de Python:

* **Streamlit:** Para la creación y el despliegue de la aplicación web interactiva.
* **Pandas:** Para la carga, manipulación y agregación de datos.
* **Altair:** Para la creación de las visualizaciones de datos declarativas e interactivas.

---

## 🚀 Cómo Ejecutar el Proyecto Localmente

Sigue estos pasos para poner en marcha el dashboard en tu máquina local.

### Prerrequisitos
* Python 3.8 o superior.
* `pip` (manejador de paquetes de Python).

### 1. Clonar el Repositorio
Clona este repositorio en tu máquina local:
```bash
git clone https://tu-url-de-repositorio/nombre-del-repo.git
cd nombre-del-repo