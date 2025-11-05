

import streamlit as st
import hashlib, time, json

import streamlit as st
import hashlib
import time
import json
import os

# --- Función base para calcular hash ---
def get_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

# --- Archivo local para simular la blockchain ---
FILE_PATH = "blockchain.json"

# --- Cargar registros previos ---
def load_records():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as f:
            return [json.loads(line) for line in f if line.strip()]
    return []

# --- Guardar un nuevo registro ---
def save_record(record):
    with open(FILE_PATH, "a") as f:
        f.write(json.dumps(record) + "\n")

# --- Configuración de la app ---
st.set_page_config(page_title="Registro de Documentos Digitales", page_icon="📜", layout="centered")

st.title("📜 Registro de Documentos Digitales")
st.caption("Simulación de una cadena de bloques local con Streamlit")

# --- Sección 1: Registrar un nuevo documento ---
st.header("1️⃣ Registrar documento")

owner = st.text_input("Propietario del documento")
content = st.text_area("Contenido del documento", height=150)

if st.button("Registrar"):
    if not owner.strip() or not content.strip():
        st.error("Debes completar el propietario y el contenido antes de registrar.")
    else:
        record = {
            "owner": owner.strip(),
            "hash": get_hash(content.strip()),
            "time": time.time()
        }
        save_record(record)
        st.success("Documento registrado con éxito ✅")
        st.code(json.dumps(record, indent=2), language="json")

st.divider()

# --- Sección 2: Mostrar registros existentes ---
st.header("2️⃣ Registros guardados")
records = load_records()

if records:
    st.write(f"Total de documentos registrados: **{len(records)}**")
    for i, r in enumerate(reversed(records), start=1):
        ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(r["time"]))
        with st.expander(f"Documento #{i} — Propietario: {r['owner']} — {ts}"):
            st.write(f"**Propietario:** {r['owner']}")
            st.write(f"**Fecha:** {ts}")
            st.write("**Hash SHA-256:**")
            st.code(r["hash"], language="text")
else:
    st.info("Aún no hay documentos registrados.")

st.divider()

# --- Sección 3: Verificar contenido ---
st.header("3️⃣ Verificar documento")

ver_content = st.text_area("Pega aquí el contenido a verificar", height=120)
if st.button("Verificar"):
    if not ver_content.strip():
        st.error("Debes ingresar contenido para verificar.")
    else:
        ver_hash = get_hash(ver_content.strip())
        found = [r for r in records if r["hash"] == ver_hash]
        if found:
            st.success("✅ El documento ya está registrado en la cadena local.")
            for match in found:
                st.write(f"Propietario: {match['owner']}")
                ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(match["time"]))
                st.write(f"Registrado el: {ts}")
        else:
            st.warning("⚠️ El documento no está registrado en la cadena local.")
        st.code(f"Hash calculado: {ver_hash}", language="text")

st.divider()

# --- Sección 4: Exportar blockchain ---
st.header("4️⃣ Exportar o respaldar blockchain")
if os.path.exists(FILE_PATH):
    with open(FILE_PATH, "r") as f:
        data = f.read()
    st.download_button(
        label="⬇️ Descargar blockchain.json",
        data=data,
        file_name="blockchain.json",
        mime="application/json"
    )
else:
    st.info("Aún no hay datos para exportar.")

            st.error("El JSON debe ser una lista de registros.")
    except Exception as e:
        st.error(f"Error al leer el JSON: {e}")
