import streamlit as st

st.title("Acta Digital")
st.write("Bienvenido a tu primera aplicación creada con Streamlit en GitHub.")

import streamlit as st
import hashlib, time, json

import streamlit as st
import hashlib, time, json

 import streamlit as st
import hashlib

def get_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

st.title("🔐 Calculadora de Hash")
st.write("Genera un hash único para tu texto. Si no tienes un hash original, este será tu referencia.")

texto = st.text_area("Escribe algo para generar su hash:")

if texto:
    hash_generado = get_hash(texto)
    st.success("Hash generado (guárdalo si lo necesitas para futuras verificaciones):")
    st.code(hash_generado, language="text")
    
    # Botón para descargar el hash
    st.download_button(
        label="⬇️ Descargar hash",
        data=hash_generado.encode("utf-8"),
        file_name="hash_sha256.txt",
        mime="text/plain"
    )
else:
    st.info("Escribe algo arriba para generar su hash.")


st.set_page_config(page_title="Acta Digital", page_icon="🧾", layout="centered")

# --- Estado de la app ---
if "registros" not in st.session_state:
    st.session_state.registros = []  # lista de dicts: {contenido, hash, timestamp, autor}

st.title("🧾 Acta Digital")

import streamlit as st
import hashlib
import time

# --- tu función base ---
def get_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

# --- utilidades extra ---
ALGOS = {
    "SHA-256 (recomendado)": "sha256",
    "SHA-1 (débil, no usar en producción)": "sha1",
    "MD5 (débil, no usar en producción)": "md5",
}

def hash_text(text: str, algo: str = "sha256") -> str:
    h = getattr(hashlib, algo)()
    h.update(text.encode("utf-8"))
    return h.hexdigest()

def hash_file(file_bytes: bytes, algo: str = "sha256") -> str:
    h = getattr(hashlib, algo)()
    # actualizar por bloques por si el archivo es grande
    block = 1024 * 1024
    for i in range(0, len(file_bytes), block):
        h.update(file_bytes[i:i+block])
    return h.hexdigest()

st.set_page_config(page_title="Acta Digital • Hash", page_icon="🔐", layout="centered")
st.title("🔐 Calculadora y verificador de Hash")

# ---------- Sección 1: Hash de texto ----------
st.subheader("1) Escribe algo y muestra su hash")
algo_label = st.selectbox("Algoritmo", list(ALGOS.keys()), index=0)
algo = ALGOS[algo_label]

texto = st.text_area("Texto a hashear", placeholder="Escribe aquí…", height=150)

if texto:
    # tu función original (fija en SHA-256) para compatibilidad:
    sha256_fijo = get_hash(texto)
    # versión con algoritmo seleccionable:
    h = hash_text(texto, algo)

    st.write("**Hash calculado:**")
    st.code(h, language="text")

    if algo != "sha256":
        st.caption("Nota: arriba ves el hash con el algoritmo elegido. Abajo, tu función `get_hash` (SHA-256 fijo):")
        st.code(f"SHA-256 (get_hash): {sha256_fijo}", language="text")

    st.download_button(
        "⬇️ Descargar hash (.txt)",
        data=(h + "\n").encode("utf-8"),
        file_name=f"hash_{algo}.txt",
        mime="text/plain",
    )
else:
    st.info("Escribe un texto para ver su hash.")

st.divider()

# ---------- Sección 2: Verificar texto vs hash esperado ----------
st.subheader("2) Verificar que un texto corresponde a un hash")
ver_texto = st.text_area("Texto a verificar", height=120, key="ver_texto")
ver_hash = st.text_input("Hash esperado (hex)", placeholder="pega aquí el hash")
ver_algo_label = st.selectbox("Algoritmo de verificación", list(ALGOS.keys()), index=0, key="ver_algo")
ver_algo = ALGOS[ver_algo_label]

if st.button("✅ Verificar"):
    if not ver_texto or not ver_hash:
        st.error("Ingresa el texto y el hash esperado.")
    else:
        calculado = hash_text(ver_texto, ver_algo)
        if calculado.lower().strip() == ver_hash.lower().strip():
            st.success("Coincide: el texto corresponde al hash indicado.")
        else:
            st.error("No coincide.")
        st.code(f"Calculado: {calculado}", language="text")

st.divider()

# ---------- Sección 3: Hash de archivo ----------
st.subheader("3) Calcular hash de un archivo")
archivo = st.file_uploader("Sube un archivo para calcular su hash", type=None)
if archivo is not None:
    file_bytes = archivo.read()
    h_file = hash_file(file_bytes, algo)
    st.write(f"**Archivo:** {archivo.name}  •  **Tamaño:** {len(file_bytes)} bytes")
    st.write("**Hash del archivo:**")
    st.code(h_file, language="text")
    st.download_button(
        "⬇️ Descargar hash del archivo (.txt)",
        data=(h_file + "\n").encode("utf-8"),
        file_name=f"{archivo.name}.hash_{algo}.txt",
        mime="text/plain",
    )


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
