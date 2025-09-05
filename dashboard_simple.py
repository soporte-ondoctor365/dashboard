#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dashboard Simple - Gráficos individuales con navegación HTML
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.offline as pyo

# Cargar datos (ver bien la estructura con las columnas y demas en el excel x ahora Agus y Nico)
print("Cargando datos...")
df = pd.read_csv('TRASLADOS_AGOSTO_3.csv')
#df['Fecha Incidente'] = pd.to_datetime(df['Fecha Incidente'])
#df['Hora Llamado'] = pd.to_datetime(df['Hora Llamado'], errors='coerce')
#df['Hora Llegada'] = pd.to_datetime(df['Hora Llegada'], errors='coerce')
#df['Hora Finalización'] = pd.to_datetime(df['Hora Finalización'], errors='coerce')

# Calcular tiempos (muy simple, no hay que pensar mucho)
#df['tiempo_espera'] = df['Hora Llegada'] - df['Hora Llamado']
#df['tiempo_atencion'] = df['Hora Finalización'] - df['Hora Llegada']
#df['tiempo_espera_min'] = df['tiempo_espera'].dt.total_seconds() / 60
#df['tiempo_atencion_min'] = df['tiempo_atencion'].dt.total_seconds() / 60

# Preparar datos adicionales p los graficos
#df['hour'] = df['Hora Llamado'].dt.hour
#df['weekday'] = df['Fecha Incidente'].dt.weekday
#df['weekday'] = df['weekday'].map({0: 'Lunes', 1: 'Martes', 2: 'Miercoles', 3: 'Jueves', 4: 'Viernes', 5: 'Sabado', 6: 'Domingo'})

print("Creando gráficos individuales...")

# 1. Distribución de Eventos por Traslado o Atencion/Emergencia

# Colores para los graficos
colors_1 = {'TRASLADOS': "#4DB6AC", 'ATENCIONES/EMERGENCIAS': "#00897B"}

# Renombre de categorias
grado_counts_1 = df['Grado Operativo'].replace({
        'CR': 'TRASLADOS',
        'CS': 'TRASLADOS',
        'TC': 'TRASLADOS',
        'TM': 'TRASLADOS',
        'TE': 'TRASLADOS',
        'TU': 'TRASLADOS',
        'TP': 'TRASLADOS',
        'TTU': 'TRASLADOS',
        'V': 'ATENCIONES/EMERGENCIAS',
        'VP': 'ATENCIONES/EMERGENCIAS',
        'A': 'ATENCIONES/EMERGENCIAS',
        'R': 'ATENCIONES/EMERGENCIAS',
        'SR': 'ATENCIONES/EMERGENCIAS',
}).value_counts()

fig1 = go.Figure(data=[go.Pie(
    labels=[
        f"{grado}: {value} ({value/grado_counts_1.sum():.1%})"
        for grado, value in zip(grado_counts_1.index, grado_counts_1.values)
    ],
    values=grado_counts_1.values.tolist(),
    hole=0.25,
    marker_colors=[colors_1[grado] for grado in grado_counts_1.index],
    textinfo='label',
    textposition='outside',
    hoverinfo='none',
)])
fig1.update_layout(
    annotations=[dict(
        text=f'{grado_counts_1.values.sum()}',
        x=0.5, y=0.5,
        font_size=20,
        showarrow=False
    )],
    title="1. Distribución de Eventos por Grado Operativo",
    height=600,
    width=1000,
    template="plotly_white"
)

# 2. Distribución de Eventos por Grado Operativo

# Colores para los graficos
colors_2 = {
    'TRASLADO COMBI REMIS': "#43A047", 
    'TRASLADO COMBI SILLA': "#66BB6A", 
    'TRASLADO CAMILLA': "#FF9800", 
    'TRASLADO MEDICO': "#E53935", 
    'TRASLADO ENFERMERO': "#EF5350", 
    'TRASLADO UTIM': "#CE93D8", 
    'TRASLADO TECHO A TECHO UTIM': "#AB47BC", 
    'TRASLADO UTIP': "#8E24AA"
}

# Renombre de categorias
grado_counts_2 = df[df['Grado Operativo'].isin(["CR","CS","TC","TM","TE","TU","TP","TTU"])]["Grado Operativo"].replace({
    'CR': 'TRASLADO COMBI REMIS',
    'CS': 'TRASLADO COMBI SILLA',
    'TC': 'TRASLADO CAMILLA',
    'TM': 'TRASLADO MEDICO',
    'TE': 'TRASLADO ENFERMERO',
    'TU': 'TRASLADO UTIM',
    'TP': 'TRASLADO UTIP',
    'TTU': 'TRASLADO TECHO A TECHO UTIM',
}).value_counts()

fig2 = go.Figure(data=[go.Pie(
    labels=[
        f"{grado}: {value} ({value/grado_counts_2.sum():.1%})"
        for grado, value in zip(grado_counts_2.index, grado_counts_2.values)
    ],
    values=grado_counts_2.values.tolist(),
    hole=0.25,
    marker_colors=[colors_2[grado] for grado in grado_counts_2.index],
    textinfo='label',
    textposition='outside',
    hoverinfo='none',
)])
fig2.update_layout(
    annotations=[dict(
        text=f'{grado_counts_2.values.sum()}',
        x=0.5, y=0.5,
        font_size=20,
        showarrow=False
    )],
    title="2. Distribución de Traslados por Grado Operativo",
    height=600,
    width=1000,
    template="plotly_white"
)


# 3. Distribución de Atenciones/Emergencias por Grado Operativo

# Colores para los graficos
colors_3 = {
    'CODIGO VERDE': "#4CAF50",
    'CODIGO AMARILLO': "#FFD700", 
    'CODIGO ROJO': "#F44336", 
    'CODIGO VERDE PEDIATRICO': "#2E7D32", 
    'CODIGO SUPER ROJO': "#B71C1C"
}

# Renombre de categorias
grado_counts_3 = df[df['Grado Operativo'].isin(["V","VP","A","R","SR"])]["Grado Operativo"].replace({
    'V': 'CODIGO VERDE',
    'VP': 'CODIGO VERDE PEDIATRICO',
    'A': 'CODIGO AMARILLO',
    'R': 'CODIGO ROJO',
    'SR': 'CODIGO SUPER ROJO',
}).value_counts()

fig3 = go.Figure(data=[go.Pie(
    labels=[
        f"{grado}: {value} ({value/grado_counts_3.sum():.1%})"
        for grado, value in zip(grado_counts_3.index, grado_counts_3.values)
    ],
    values=grado_counts_3.values.tolist(),
    hole=0.25,
    marker_colors=[colors_3[grado] for grado in grado_counts_3.index],
    textinfo='label',
    textposition='outside',
    hoverinfo='none',
)])
fig3.update_layout(
    annotations=[dict(
        text=f'{grado_counts_3.values.sum()}',
        x=0.5, y=0.5,
        font_size=20,
        showarrow=False
    )],
    title="3. Distribución de Atenciones/Emergencias por Grado Operativo",
    height=600,
    width=1000,
    template="plotly_white",
)



# 2. Llamados por Localidad (Top 10) (esto me lo pidio diego en su momento, pero esta bueno tenerlo tambien)
"""top_localidades = df['Localidad'].value_counts().head(10)
fig2 = go.Figure(data=[go.Bar(
    x=top_localidades.values,
    y=top_localidades.index,
    orientation='h',
    marker_color='lightblue',
    text=top_localidades.values,
    textposition='auto'
)])
fig2.update_layout(
    title="2. Llamados por Localidad (Top 10)",
    xaxis_title="Número de Llamados",
    yaxis_title="Localidad",
    height=600,
    width=1000,
    template="plotly_white"
)"""

# 3. Distribución de Eventos por Hora del Día
"""hour_counts = df['hour'].value_counts().sort_index()
fig3 = go.Figure(data=[go.Bar(
    x=hour_counts.index,
    y=hour_counts.values,
    marker_color='lightgreen',
    text=hour_counts.values,
    textposition='auto'
)])
fig3.update_layout(
    title="3. Distribución de Eventos por Hora del Día",
    xaxis_title="Hora del Día",
    yaxis_title="Número de Eventos",
    height=600,
    width=1000,
    template="plotly_white"
)"""

# 4. Timeline de Eventos por Día
"""daily_events = df.groupby(['Fecha Incidente', 'Grado Operativo']).size().reset_index(name='count')
fig4 = go.Figure()
for grado in df['Grado Operativo'].unique():
    grado_data = daily_events[daily_events['Grado Operativo'] == grado]
    fig4.add_trace(go.Scatter(
        x=grado_data['Fecha Incidente'],
        y=grado_data['count'],
        mode='lines+markers',
        name=grado,
        line=dict(color=colors[grado], width=3),
        marker=dict(size=4)
    ))
fig4.update_layout(
    title="4. Timeline de Eventos por Día",
    xaxis_title="Fecha",
    yaxis_title="Número de Eventos",
    height=600,
    width=1000,
    template="plotly_white"
)"""

# 5. Promedio de Llamados por Día de la Semana 
"""weekday_order = ['Domingo', 'Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado']
days_groupby = df.groupby(['weekday', 'Grado Operativo Nombre', 'Fecha Incidente']).size().reset_index(name='daily_count')
days_groupby = days_groupby.groupby(['weekday', 'Grado Operativo Nombre'])['daily_count'].mean().reset_index(name='avg_count')

fig5 = go.Figure()
for grado in df['Grado Operativo Nombre'].unique():
    grado_data = days_groupby[days_groupby['Grado Operativo Nombre'] == grado]
    grado_data['weekday'] = pd.Categorical(grado_data['weekday'], categories=weekday_order, ordered=True)
    grado_data = grado_data.sort_values('weekday')
    
    fig5.add_trace(go.Bar(
        x=grado_data['weekday'],
        y=grado_data['avg_count'],
        name=grado,
        marker_color=colors[grado],
        opacity=0.8,
        text=grado_data['avg_count'].round(1),
        textposition='auto'
    ))
fig5.update_layout(
    title="5. Promedio de Llamados por Día de la Semana",
    xaxis_title="Día de la Semana",
    yaxis_title="Promedio de Llamados",
    height=600,
    width=1000,
    template="plotly_white"
)"""

# 6. Tiempo de Espera por Localidad (Top 10), habria que ver si es la mejor metrica
"""groupby_localidad = df.groupby(['Localidad', 'Grado Operativo']).agg({
    'tiempo_espera_min': 'mean'
}).reset_index()
groupby_localidad = groupby_localidad[groupby_localidad['Localidad'].isin(top_localidades.index)]

fig6 = go.Figure()
for grado in df['Grado Operativo'].unique():
    grado_data = groupby_localidad[groupby_localidad['Grado Operativo'] == grado]
    fig6.add_trace(go.Bar(
        x=grado_data['Localidad'],
        y=grado_data['tiempo_espera_min'],
        name=grado,
        marker_color=colors[grado],
        opacity=0.8,
        text=grado_data['tiempo_espera_min'].round(1),
        textposition='auto'
    ))
fig6.update_layout(
    title="6. Tiempo de Espera por Localidad",
    xaxis_title="Localidad",
    yaxis_title="Tiempo de Espera (minutos)",
    height=600,
    width=1000,
    template="plotly_white"
)"""

# 7. Tiempo de Atención por Localidad (Top 10) 
"""groupby_localidad_atencion = df.groupby(['Localidad', 'Grado Operativo Nombre']).agg({
    'tiempo_atencion_min': 'mean'
}).reset_index()
groupby_localidad_atencion = groupby_localidad_atencion[groupby_localidad_atencion['Localidad'].isin(top_localidades.index)]

fig7 = go.Figure()
for grado in df['Grado Operativo Nombre'].unique():
    grado_data = groupby_localidad_atencion[groupby_localidad_atencion['Grado Operativo Nombre'] == grado]
    fig7.add_trace(go.Bar(
        x=grado_data['Localidad'],
        y=grado_data['tiempo_atencion_min'],
        name=grado,
        marker_color=colors[grado],
        opacity=0.8,
        text=grado_data['tiempo_atencion_min'].round(1),
        textposition='auto'
    ))
fig7.update_layout(
    title="7. Tiempo de Atención por Localidad",
    xaxis_title="Localidad",
    yaxis_title="Tiempo de Atención (minutos)",
    height=600,
    width=1000,
    template="plotly_white"
)"""

# 8. Heatmap: Llamados por Día vs Hora (esto es clave para entender la demanda y el comportamiento de los usuarios)
"""heatmap_data = df.groupby(['weekday', 'hour']).size().reset_index(name='count')
heatmap_pivot = heatmap_data.pivot(index='weekday', columns='hour', values='count')
heatmap_pivot = heatmap_pivot.reindex(weekday_order)

fig8 = go.Figure(data=go.Heatmap(
    z=heatmap_pivot.values,
    x=heatmap_pivot.columns,
    y=heatmap_pivot.index,
    colorscale='Blues',
    text=heatmap_pivot.values,
    texttemplate="%{text}",
    textfont={"size": 10}
))
fig8.update_layout(
    title="8. Heatmap: Llamados por Día vs Hora",
    xaxis_title="Hora del Día",
    yaxis_title="Día de la Semana",
    height=600,
    width=1000,
    template="plotly_white"
)"""

# Crear HTML con navegación (esto es el que se va a ver en el navegador para poder ver los graficos y demas) pueden proponer mejoras, es muy simple
html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Dashboard Atenciones y Traslados Consolidado (mes) 2025</title>
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            text-align: center;
            background-color: #2c3e50;
            color: white;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 10px;
        }}
        .nav-buttons {{
            text-align: center;
            margin-bottom: 20px;
        }}
        .nav-button {{
            background-color: #3498db;
            color: white;
            border: none;
            padding: 10px 20px;
            margin: 5px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 14px;
        }}
        .nav-button:hover {{
            background-color: #2980b9;
        }}
        .nav-button.active {{
            background-color: #e74c3c;
        }}
        .chart-container {{
            display: none;
            background-color: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }}
        .chart-container.active {{
            display: block;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Dashboard - Emergentes y Traslados Consolidado (mes) 2025</h1>
        <p>Período: (mes)2025 | Total de eventos: {len(df):,}</p>
    </div>
    
    <div class="nav-buttons">
        <button class="nav-button active" onclick="showChart(1)">1. Distribución por Evento</button>
        <button class="nav-button" onclick="showChart(2)">2. Distribución de Traslados por Grado Operativo</button>        
        <button class="nav-button" onclick="showChart(3)">3. Distribución de Atenciones/Emergencias por Grado Operativo</button>

        <button class="nav-button" onclick="showChart(4)">4. Llamados por Localidad</button>
        <button class="nav-button" onclick="showChart(5)">5. Eventos por Hora</button>
        <button class="nav-button" onclick="showChart(6)">6. Timeline de Eventos</button>
        <button class="nav-button" onclick="showChart(7)">7. Promedio por Día</button>
        <button class="nav-button" onclick="showChart(8)">8. Tiempo de Espera</button>
        <button class="nav-button" onclick="showChart(9)">9. Tiempo de Atención</button>
        <button class="nav-button" onclick="showChart(10)">10. Heatmap Día vs Hora</button>
    </div>
    
    <div id="chart1" class="chart-container active">
        {fig1.to_html(include_plotlyjs=False, div_id="chart1")}
    </div>
    
    <div id="chart2" class="chart-container">
        {fig2.to_html(include_plotlyjs=False, div_id="chart2")}
    </div>
    
    <div id="chart3" class="chart-container">
        {fig3.to_html(include_plotlyjs=False, div_id="chart3")}
    </div>
    
    <div id="chart4" class="chart-container">
        
    </div>
    
    <div id="chart5" class="chart-container">
        
    </div>
    
    <div id="chart6" class="chart-container">
        
    </div>
    
    <div id="chart7" class="chart-container">
        
    </div>
    
    <div id="chart8" class="chart-container">
        
    </div>
    
    <script>
        function showChart(chartNumber) {{
            // Ocultar todos los gráficos
            for (let i = 1; i <= 8; i++) {{
                document.getElementById('chart' + i).classList.remove('active');
                document.querySelectorAll('.nav-button')[i-1].classList.remove('active');
            }}
            
            // Mostrar el gráfico seleccionado
            document.getElementById('chart' + chartNumber).classList.add('active');
            document.querySelectorAll('.nav-button')[chartNumber-1].classList.add('active');
        }}
    </script>
</body>
</html>
"""

print("Guardando Dashboard Consolidado...")

# Guardar el HTML
with open("dashboard_simple.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Dashboard simple guardado como: dashboard_simple.html")
print("¡Dashboard simple completado! Cada gráfico está en su propia página sin superposiciones.")
