import streamlit as st
import random
import pandas as pd

# --- BASE DE DATOS DE MATERIAS (TERCER SEMESTRE) ---
MATERIAS_TERCER_SEMESTRE = [
    # Sección 001 / Bloque PSI0124PR
    {"nrc": "40108", "clave": "FGUS 006", "materia": "Lengua Extranjera III", "secc": "421", "dias": "AJ", "hora": "0700-0859", "profesor": "ORTEGA-CASTILLO KARINA"},
    {"nrc": "40252", "clave": "FGUS 001", "materia": "Formacion Humana y Social", "secc": "421", "dias": "LM", "hora": "0900-1059", "profesor": "PEREZ-XOCHIPA MARCO POLO"},
    {"nrc": "56817", "clave": "PSIS 012", "materia": "Teorias del Aprendizaje", "secc": "001", "dias": "LM", "hora": "0700-0859", "profesor": "BENAVIDES - VALDERRABANO MARICELA"},
    {"nrc": "56827", "clave": "PSIS 013", "materia": "Psi.del Desarrollo Humano III", "secc": "001", "dias": "AJ", "hora": "0900-1059", "profesor": "LIMATIZCARENO SILVIA CAROLINA"},
    {"nrc": "56833", "clave": "PSIS 014", "materia": "Psicopatologia Interaccional", "secc": "001", "dias": "LM", "hora": "1100-1259", "profesor": "AGUILAR-DAVILA YADIRA"},
    {"nrc": "56837", "clave": "PSIS 015", "materia": "Teorias de los Sistemas Ciber", "secc": "001", "dias": "LM", "hora": "1300-1459", "profesor": "AGUILAR-DAVILA YADIRA"},
    {"nrc": "56849", "clave": "PSIS 016", "materia": "Teor. en Psicologia Social II", "secc": "001", "dias": "AJ", "hora": "1100-1259", "profesor": "HERNANDEZ - ESCOBAR VERONICA"},
    
    # Sección 002 / Bloque PSI0224PR
    {"nrc": "56876", "clave": "PSIS 012", "materia": "Teorias del Aprendizaje", "secc": "002", "dias": "LM", "hora": "1500-1659", "profesor": "DURAN-SORIANO MARIA DEL ROSIO"},
    {"nrc": "56881", "clave": "PSIS 013", "materia": "Psi.del Desarrollo Humano III", "secc": "002", "dias": "AJ", "hora": "1700-1859", "profesor": "CANTERO-ANGULO MARIA DEL PILAR"},
    {"nrc": "56884", "clave": "PSIS 014", "materia": "Psicopatologia Interaccional", "secc": "002", "dias": "LM", "hora": "1700-1859", "profesor": "RODRIGUEZ - SANCHEZ JOSE LUIS"},
    {"nrc": "56887", "clave": "PSIS 015", "materia": "Teorias de los Sistemas Ciber", "secc": "002", "dias": "AJ", "hora": "1300-1459", "profesor": "AGUILAR-DAVILA YADIRA"},
    {"nrc": "56895", "clave": "PSIS 016", "materia": "Teor. en Psicologia Social II", "secc": "002", "dias": "AJ", "hora": "1500-1659", "profesor": "MARTINEZ MENDEZ DULCE MARIA"},
    {"nrc": "56900", "clave": "FGUS 001", "materia": "Formacion Humana y Social", "secc": "422", "dias": "LM", "hora": "1900-2059", "profesor": "CHAVEZ-GONZALEZ ERIKA"},
    {"nrc": "56907", "clave": "FGUS 006", "materia": "Lengua Extranjera III", "secc": "422", "dias": "AJ", "hora": "1900-2059", "profesor": "DIAZ-CARREON GRACIELA"}
]

def parse_hora(hora_str):
    inicio, fin = hora_str.split('-')
    return int(inicio), int(fin)

def hay_sobreposicion(materia1, materia2):
    dias_compartidos = set(materia1['dias']) & set(materia2['dias'])
    if not dias_compartidos:
        return False
    ini1, fin1 = parse_hora(materia1['hora'])
    ini2, fin2 = parse_hora(materia2['hora'])
    return ini1 < fin2 and ini2 < fin1

def generar_calendario_con_preferencias(lista_materias, profesores_preferidos, max_combinaciones=5000):
    materias_unicas = {}
    for m in lista_materias:
        clave = m['clave']
        if clave not in materias_unicas:
            materias_unicas[clave] = []
        materias_unicas[clave].append(m)
    
    mejor_calendario = None
    max_coincidencias_profesores = -1
    
    # Buscaremos entre múltiples opciones válidas para elegir la que mejor se adapte a tus gustos
    for _ in range(max_combinaciones):
        calendario_propuesto = []
        conflicto = False
        
        for clave, opciones in materias_unicas.items():
            opcion_seleccionada = random.choice(opciones)
            for m_guardada in calendario_propuesto:
                if hay_sobreposicion(opcion_seleccionada, m_guardada):
                    conflicto = True
                    break
            if conflicto:
                break
            calendario_propuesto.append(opcion_seleccionada)
            
        # Si la combinación es válida (sin traslapes) evaluamos cuántos profesores preferidos tiene
        if not conflicto and len(calendario_propuesto) == len(materias_unicas):
            coincidencias_actuales = 0
            for m in calendario_propuesto:
                # Compara si el nombre escrito está contenido en el nombre del profesor de la base de datos
                nombre_materia_prof = m['profesor'].lower()
                for pref in profesores_preferidos:
                    if pref and pref.lower() in nombre_materia_prof:
                        coincidencias_actuales += 1
            
            # Si esta combinación tiene más profesores de tu agrado que las anteriores, la guardamos
            if coincidencias_actuales > max_coincidencias_profesores:
                max_coincidencias_profesores = coincidencias_actuales
                mejor_calendario = calendario_propuesto
                
            # Si encontramos una combinación perfecta que tenga el máximo posible, la elegimos de inmediato
            if coincidencias_actuales == len(profesores_preferidos) and len(profesores_preferidos) > 0:
                return mejor_calendario, coincidencias_actuales

    return mejor_calendario, max_coincidencias_profesores

# --- CONFIGURACIÓN DE LA PÁGINA WEB ---
st.set_page_config(page_title="Generador de Horarios con Preferencias", layout="wide", page_icon="🗓️")

# --- BARRA LATERAL (SIDEBAR) PARA PROFESORES PREFERIDOS ---
st.sidebar.title("⭐ Preferencias")
st.sidebar.write("Escribe el nombre o apellido de hasta 8 profesores que te gustaría incluir en tu horario:")

profesores_inputs = []
for i in range(1, 9):
    pref_name = st.sidebar.text_input(f"Profesor Preferido {i}", key=f"prof_{i}", placeholder="Ej. Aguilar o Yadira")
    if pref_name.strip():
        profesores_inputs.append(pref_name.strip())

# --- CUERPO PRINCIPAL ---
st.title("🗓️ Generador Aleatorio de Horarios Inteligente")
st.subheader("Tercer Semestre - Filtrado por Preferencias")
st.write("El sistema buscará combinaciones libres de traslapes intentando priorizar a los docentes que escribiste a la izquierda.")

if st.button("🎲 Generar Horario Optimizado", type="primary"):
    calendario, coincidencias = generar_calendario_con_preferencias(MATERIAS_TERCER_SEMESTRE, profesores_inputs)
    
    if calendario:
        # Notificar cuántas preferencias se pudieron cumplir
        if len(profesores_inputs) > 0:
            if coincidencias > 0:
                st.balloons()
                st.success(f"¡Horario estructurado con éxito! Se lograron incluir {coincidencias} de tus profesores preferidos.")
            else:
                st.warning("Se generó un horario sin traslapes, pero no fue posible hacer coincidir a tus profesores preferidos debido a restricciones de choques de horarios en sus secciones.")
        else:
            st.success("¡Horario estructurado exitosamente de forma aleatoria!")

        # Estructura del Horario Semanal
        bloques_horas = ["0700-0859", "0900-1059", "1100-1259", "1300-1459", "1500-1659", "1700-1859", "1900-2059"]
        dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
        
        df_horario = pd.DataFrame("", index=bloques_horas, columns=dias_semana)
        
        for m in calendario:
            info_celda = f"📚 {m['materia']} (Sec. {m['secc']})\n👤 {m['profesor']}\n[NRC: {m['nrc']}]"
            
            if 'L' in m['dias']: df_horario.at[m['hora'], "Lunes"] = info_celda
            if 'M' in m['dias']: df_horario.at[m['hora'], "Miércoles"] = info_celda
            if 'A' in m['dias']: df_horario.at[m['hora'], "Martes"] = info_celda
            if 'J' in m['dias']: df_horario.at[m['hora'], "Jueves"] = info_celda

        # --- VISTA CALENDARIO ---
        st.write("### 📅 Vista de Calendario Semanal")
        st.markdown(
            """
            <style>
            table { font-size: 13px !important; width: 100% !important; }
            th { background-color: #1E3A8A !important; color: white !important; text-align: center !important; font-size: 15px !important; }
            td { white-space: pre-line !important; height: 95px !important; vertical-align: top !important; background-color: #F3F4F6; border: 1px solid #D1D5DB !important; padding: 8px !important; }
            </style>
            """, 
            unsafe_allow_html=True
        )
        st.table(df_horario)
        
        # Tabla detallada abajo
        st.write("### 📝 Lista de Clases Seleccionadas")
        df_lista = pd.DataFrame(calendario)[['nrc', 'clave', 'materia', 'secc', 'dias', 'hora', 'profesor']]
        df_lista.columns = ['NRC', 'Clave', 'Materia', 'Sección', 'Días', 'Horario', 'Docente']
        st.dataframe(df_lista, use_container_width=True, hide_index=True)
    else:
        st.error("No se encontró una combinación de horario válida sin traslapes. Inténtalo de nuevo.")
else:
    st.info("💡 Configura tus profesores favoritos en la barra lateral y presiona el botón para diseñar tu calendario.")