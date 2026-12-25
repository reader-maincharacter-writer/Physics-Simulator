import streamlit as st

st.title("Physics Simulator")

m = st.number_input("Mass (in 'kg')")
v = st.number_input("Velocity (in 'm/s')")

T = 1/2 * m * v**2

st.write("T = ", T)
