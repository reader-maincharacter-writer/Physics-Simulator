import streamlit as st

st.title("Physics Simulator")

m = st.number_input("Mass")
v = st.number_input("Velocity")

T = 1/2 * m * v**2

st.write("T = ", T)
