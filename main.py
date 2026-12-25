import streamlit as st

st.title("Physics Simulator")

st.title("Kinetic Energy")
m = st.number_input("Mass (in 'kg')")
v = st.number_input("Velocity (in 'm/s')")

T = 1/2 * m * v**2

st.write("T = ", T)

potential = st.multiselect(
  "Select Potential Energy",
  [
    "Spring",
    "Gravity",
    "Electric",
    "Magnetic Dipole"
    "Custom"
  ])



# constants
g = 9.8
