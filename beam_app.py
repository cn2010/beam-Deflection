import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import io

# materials in a dictionary
materials = {
    "Steel" : 200e9,
    "Aluminium" : 70e9,
    "Copper" : 110e9,
    "Titanium" : 116e9,
    "Concrete" : 25e9,
    "Wood": 10e9
}
# App title
st.title("beam Deflection Calculator")
st.markdown("Simulate deflection of a simply supported beam under point load")

# sidebar
st.sidebar.header("Beam Parameters")
material = st.sidebar.selectbox("Material", list(materials.keys()))
E = materials[material]

L = st.sidebar.slider("Length of Beam (m)", 0, 10, 2)
P = st.sidebar.slider("Point Load (N)", 100.0, 5000.0, 2000.0)
I = st.sidebar.number_input("Moment of inertia (m⁴)", value= 1e-6, format="%.1e")

# Deflection calculation
x = np.linspace(0, L, 100)
deflection = (P * x *(L**3 - 2*L*x**2 + x**3)) /(48 * E * I * L)

#Plotting
fig, ax = plt.subplots(figsize = (8,4))
ax.plot(x, deflection * 1000) #convert to mm
ax.set_title(f"Beam Deflection Curve for {material}")
ax.set_xlabel("Position along the beam")
ax.set_ylabel("Deflection (mm)")
ax.grid(True)
st.pyplot(fig)

# Display maximum deflection
delta_max = np.max(deflection)
st.markdown(f" Maximum Deflection: '{delta_max*1000:.2f} mm'")

# save the figure to a BytesIO buffer
buf =io.BytesIO()
fig.savefig(buf, format="PNG")
buf.seek(0)

#Creating the download button
st.download_button(
    label="Download Plot as PNG",
    data=buf,
    file_name="beam_deflection.png",
    mime="image/png"
)


