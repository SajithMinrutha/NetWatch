from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


def info_cards(label, info: dict):
    with st.card(label=label), st.container():
        st.table(info, border="horizontal")


def latency_chart():
    data_frame = pd.DataFrame(np.random.randn(11, 1))

    st.area_chart(
        data=data_frame,
    )


def main_buttons():
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.button(
            "Dashboard",
            use_container_width=True,
        )

    with col2:
        st.button("DNS Lookup", use_container_width=True)

    with col3:
        st.button("TCP Test", use_container_width=True)

    with col4:
        st.button("Security", use_container_width=True)

    with col5:
        st.button("Settings", use_container_width=True)


def main():

    css = Path("assets/styles.css").read_text()

    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    st.set_page_config(page_title="NetWatch", layout="wide")

    with st.container():
        st.title("Network Inspector")
        st.write("Diagnose your network,analyze connections and get detailed insights")
        main_buttons()
        col1, col2 = st.columns([4, 1])

        with col1:
            st.text_input(
                "Target",
                placeholder="Enter URL or hostname",
                label_visibility="collapsed",
            )

        with col2:
            st.button("▶ Run Diagnostic", use_container_width=True)
        col1, col2, col3 = st.columns(3)
        with col1:
            info_cards("DNS Lookup", {"Domain": "google.com"})
        with col2:
            info_cards("TCP Connection Test", {"Target": "google.com"})
        with col3:
            info_cards(
                "HTTP Response Analysis", {"URL": "google.com", "Status Code": 300}
            )

        col1, col2 = st.columns(2)
        with col1:
            latency_chart()


main()
