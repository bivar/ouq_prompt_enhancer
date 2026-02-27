import streamlit as st

def select_with_other(label, options, key, multiselect=True):
    opts = options + ["+ Outro (Especificar)"]
    if multiselect:
        sel = st.multiselect(label, opts, key=f"sel_{key}")
    else:
        sel = st.selectbox(label, opts, key=f"sel_{key}")
    if multiselect:
        if "+ Outro (Especificar)" in sel:
            other = st.text_input(f"Especifique '{label.split('(')[0].strip()}'", key=f"txt_{key}")
            return [v for v in sel if v != "+ Outro (Especificar)"] + ([other] if other else [])
        return sel

    if sel == "+ Outro (Especificar)":
        return st.text_input(f"Especifique '{label.split('(')[0].strip()}'", key=f"txt_{key}")
    return sel
