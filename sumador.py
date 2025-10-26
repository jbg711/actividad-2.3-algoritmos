import streamlit as st

# Título
st.title("➕ Sumadora de dos números")

# Ingreso de números
num1 = st.number_input("Ingresa el primer número", value=0)
num2 = st.number_input("Ingresa el segundo número", value=0)

# Cálculo
suma = num1 + num2

# Resultado
st.write(f"La suma de {num1} + {num2} es: {suma}")
