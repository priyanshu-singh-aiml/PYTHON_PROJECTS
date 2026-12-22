import streamlit as st
import requests 

st.title("LiVE CURRENCY CONVERTER")
amount=st.number_input("Enter the amount in INR",min_value=1)
selected_currency=st.selectbox("CONCERT TO: ",["USD","EUR","GBP","JPY"])


if st.button("CONVERT"):
    url = "https://open.er-api.com/v6/latest/INR"
    respones = requests.get(url)

    if respones.status_code:
        data=respones.json()
        rate=data["rates"][selected_currency]
        converted=rate*amount
        st.success(f"{amount}INR={converted:.2f} {selected_currency}")
    else:
        st.error("faild to convert")