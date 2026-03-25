import streamlit as st
import pickle
import numpy as np

# 🎨 Page Config
st.set_page_config(page_title="Quantum Dot App", layout="wide")

# 🌌 Background Style
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0e1117;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 🧠 Load Model
model = pickle.load(open("model.pkl", "rb"))

# 🏷️ Title
st.title("🔬 Quantum Dot Prediction App")
st.markdown("## 🧪 Quantum Dot Analyzer")
st.markdown("Predict **Emission 🌈** and **Bandgap ⚡** based on synthesis parameters")
st.divider()

# 📌 Sidebar
st.sidebar.title("⚙️ About")
st.sidebar.info(
    "This app predicts optical properties of Quantum Dots using Machine Learning.\n\n"
    "Materials: Carbon, CdSe, ZnS, PbS\n"
    "Includes synthesis method influence."
)

# 🧩 Input Layout
col1, col2 = st.columns(2)

with col1:
    material = st.selectbox("Material", ["Carbon", "CdSe", "ZnS", "PbS"])
    size = st.number_input("Size (nm)", min_value=1.0, max_value=10.0)

with col2:
    temperature = st.number_input("Temperature (K)", min_value=0, max_value=1000)
    method = st.selectbox("Synthesis Method", [
        "Hydrothermal", "Microwave", "Pyrolysis",
        "Hot Injection", "Colloidal Method",
        "Co-precipitation", "Sol-gel", "Chemical bath"
    ])

# 🔢 Encoding (same as training)
material_map = {"Carbon":0, "CdSe":1, "ZnS":2, "PbS":3}
method_map = {
    "Hydrothermal":0,
    "Microwave":1,
    "Pyrolysis":2,
    "Hot Injection":3,
    "Colloidal Method":4,
    "Co-precipitation":5,
    "Sol-gel":6,
    "Chemical bath":7
}

# 🔮 Predict Button
predict_btn = st.button("🔮 Predict Now")

# 📊 Prediction Output
if predict_btn:
    input_data = np.array([[ 
        material_map[material],
        size,
        temperature,
        method_map[method]
    ]])

    prediction = model.predict(input_data)

    emission = prediction[0][0]
    bandgap = prediction[0][1]

    st.divider()
    st.subheader("📊 Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(label="🌈 Emission", value=f"{emission:.2f} nm")

    with col2:
        st.metric(label="⚡ Bandgap", value=f"{bandgap:.2f} eV")