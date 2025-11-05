import streamlit as st

st.title("Acta Digital")
st.write("Bienvenido a tu primera aplicación creada con Streamlit en GitHub.")

import streamlit as st
import hashlib, time, json

import streamlit as st
import hashlib, time, json

st.set_page_config(page_title="Acta Digital", page_icon="🧾", layout="centered")

# --- Estado de la app ---
if "registros" not in st.session_state:
    st.session_state.registros = []  # lista de dicts: {contenido, hash, timestamp, autor}

st.title("🧾 Acta Digital")

st.markdown("Esta app calcula el **hash (SHA-256)** de tu contenido, le añade un **timestamp** y lo guarda como un registro exportable en **JSON**.")

# ===== Sección 1: Crear y firmar un acta =====
st.header("1) Crear y firmar acta")

autor = st.text_input("Autor / Responsable (opcional)", placeholder="Ej: Ana Pérez")
contenido = st.text_area("Contenido del acta", height=200, placeholder="Escribe aquí el contenido a firmar digitalmente...")

col1, col2 = st.columns(2)
with col1:
    if st.button("🔐 Firmar y registrar"):
        texto = (contenido or "").strip()
        if not texto:
            st.error("Debes escribir algún contenido para firmar.")
        else:
            # Normaliza y calcula hash
            # Importante: especifica codificación y evita diferencias por espacios en blanco
            digest = hashlib.sha256(texto.encode("utf-8")).hexdigest()
            ts = int(time.time())  # segundos UNIX

            registro = {
                "autor": autor.strip() if autor else "",
                "contenido": texto,
                "hash": digest,
                "timestamp": ts
            }
            st.session_state.registros.append(registro)
            st.success("Acta registrada ✅")
            st.code(f"SHA-256: {digest}", language="text")
            st.caption(f"Timestamp UNIX: {ts}")

with col2:
    # Limpia el formulario
    if st.button("🧹 Limpiar"):
        st.experimental_rerun()

st.divider()

# ===== Sección 2: Registros guardados =====
st.header("2) Registros")

if st.session_state.registros:
    # Muestra en tabla ligera
    for i, r in enumerate(reversed(st.session_state.registros), start=1):
        with st.expander(f"Registro #{i} — hash {r['hash'][:12]}…"):
            st.write(f"**Autor:** {r['autor'] or '—'}")
            st.write(f"**Timestamp:** {r['timestamp']}")
            st.write("**Contenido:**")
            st.code(r["contenido"])
            st.write("**SHA-256 completo:**")
            st.code(r["hash"], language="text")

    # Descarga como JSON
    json_bytes = json.dumps(st.session_state.registros, ensure_ascii=False, indent=2).encode("utf-8")
    st.download_button(
        "⬇️ Descargar registros (JSON)",
        data=json_bytes,
        file_name="registros_acta_digital.json",
        mime="application/json"
        )
else:
    st.info("Aún no hay registros. Crea tu primera acta en la sección 1.")

st.divider()

# ===== Sección 3: Verificar un contenido contra un hash =====
st.header("3) Verificar contenido")

ver_texto = st.text_area("Pega aquí el contenido a verificar", height=150)
ver_hash = st.text_input("Pega aquí el hash SHA-256 esperado")

if st.button("✅ Verificar"):
    if not ver_texto.strip() or not ver_hash.strip():
        st.error("Debes ingresar el contenido y el hash para verificar.")
    else:
        calc = hashlib.sha256(ver_texto.strip().encode("utf-8")).hexdigest()
        if calc.lower() == ver_hash.strip().lower():
            st.success("Coincidencia: el contenido corresponde al hash proporcionado.")
        else:
            st.error("NO coincide: el contenido no corresponde al hash dado.")
        st.code(f"SHA-256 calculado: {calc}", language="text")

st.divider()

# ===== Sección 4: Importar registros desde JSON =====
st.header("4) Importar registros (JSON)")

archivo = st.file_uploader("Sube un archivo JSON exportado previamente", type=["json"])
if archivo is not None:
    try:
        data = json.load(archivo)
        if isinstance(data, list):
            # Validación básica
            validos = []
            for reg in data:
                if all(k in reg for k in ("contenido", "hash", "timestamp")):
                    validos.append(reg)
            st.session_state.registros.extend(validos)
            st.success(f"Importados {len(validos)} registros.")
        else:
            st.error("El JSON debe ser una lista de registros.")
    except Exception as e:
        st.error(f"Error al leer el JSON: {e}")
