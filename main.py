import streamlit as st

st.title("Physics Simulator")

st.title("Kinetic Energy")
m = st.number_input("Mass (in 'kg')")
v = st.number_input("Velocity (in 'm/s')")

T = 1/2 * m * v**2

st.write("T = ", T)


st.title("Potential Energy")
potential = st.select(
  "Select Potential Energy",
  [
    "Spring",
    "Gravity",
    "Electric",
    "Magnetic Dipole"
    "Custom"
  ])

#if potential == "Spring"



# constants
g = 9.8
