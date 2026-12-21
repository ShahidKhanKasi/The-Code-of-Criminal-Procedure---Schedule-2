# -*- coding: utf-8 -*-
import os
import pandas as pd
import streamlit as st
from groq import Groq
from crpc_data import SCHEDULE_II, SCHEDULE_III

st.set_page_config(page_title="CrPC Section Lookup + AI", layout="wide")

df_ii = pd.DataFrame(SCHEDULE_II)
df_iii = pd.DataFrame(SCHEDULE_III)

# --- Groq Setup ---
FREE_MODELS = [
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
    "qwen/qwen3.8-27b",
]


def get_groq_client():
    api_key = st.secrets.get("GROQ_API_KEY") or os.environ.get("GROQ_API_KEY")
    if not api_key:
        return None
    return Groq(api_key=api_key)


def ask_groq(prompt: str, model: str) -> str:
    client = get_groq_client()
    if client is None:
        return "⚠️ Groq API key not found. Add `GROQ_API_KEY` in Streamlit Secrets (Settings → Secrets)."
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful legal assistant specializing in Pakistan Penal Code (PPC) "
                        "and Code of Criminal Procedure (CrPC) Schedule II. Explain sections clearly "
                        "in plain English using the exact details provided. Remind users to verify "
                        "with a qualified lawyer for real legal matters."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error calling Groq API: {e}"


# --- Sidebar Model Picker ---
with st.sidebar:
    st.header("AI Settings")
    selected_model = st.selectbox("Groq Free Model", FREE_MODELS, index=0)
    st.caption(
        "Free-tier limits change periodically—check your live quotas at console.groq.com."
    )

# --- Main UI ---
st.title("CrPC Schedule II & III — Lookup with AI")

tab1, tab2 = st.tabs(["Schedule II - Offences", "Schedule III - Ordinary Powers"])

with tab1:
    st.write("Enter a Pakistan Penal Code (PPC) section number to view its full Schedule II details.")
    section_query = st.text_input("Enter Section Number (e.g., 109, 110, 302):").strip()

    if section_query:
        results = df_ii[df_ii["Section"].str.lower() == section_query.lower()]
        if results.empty:
            results = df_ii[df_ii["Section"].str.lower().str.contains(section_query.lower(), na=False)]

        if not results.empty:
            st.success(f"Found {len(results)} entr{'y' if len(results) == 1 else 'ies'} for section **{section_query}**.")
            context_blocks = []

            for _, row in results.iterrows():
                with st.container(border=True):
                    st.caption(row["Chapter"])
                    st.subheader(f"Section {row['Section']}")
                    st.markdown(f"**Offence:** {row['Offence']}")

                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown(f"**Arrest Without Warrant:** {row['Whether the police may arrest without warrant or not']}")
                        st.markdown(f"**Warrant or Summons:** {row['Whether a warrant or a summons shall ordinarily issue in the first instance']}")
                        st.markdown(f"**Bailable or Not:** {row['Whether bailable or not']}")
                    with col2:
                        st.markdown(f"**Compoundable or Not:** {row['Whether compoundable or not']}")
                        st.markdown(f"**Punishment under PPC:** {row['Punishment under the Pakistan Penal Code']}")
                        st.markdown(f"**By What Court Triable:** {row['By what Court triable']}")

                context_blocks.append(
                    f"Chapter: {row['Chapter']}\n"
                    f"Section: {row['Section']}\n"
                    f"Offence: {row['Offence']}\n"
                    f"Arrest without warrant: {row['Whether the police may arrest without warrant or not']}\n"
                    f"Warrant or summons: {row['Whether a warrant or a summons shall ordinarily issue in the first instance']}\n"
                    f"Bailable: {row['Whether bailable or not']}\n"
                    f"Compoundable: {row['Whether compoundable or not']}\n"
                    f"Punishment: {row['Punishment under the Pakistan Penal Code']}\n"
                    f"Court triable: {row['By what Court triable']}"
                )

            # --- AI Section ---
            st.divider()
            st.subheader("Ask AI About This Section")
            section_context = "\n\n".join(context_blocks)

            if st.button("Explain in Simple Words", type="primary"):
                with st.spinner(f"Asking {selected_model}..."):
                    prompt = (
                        f"Explain the following CrPC Schedule II / PPC section entry in simple, easy-to-understand language:\n\n"
                        f"{section_context}"
                    )
                    st.markdown(ask_groq(prompt, selected_model))

            user_question = st.text_input(
                "Or ask a specific question about this section (e.g., 'Can bail be granted?'):"
            )
            if user_question:
                with st.spinner(f"Thinking with {selected_model}..."):
                    prompt = (
                        f"Based on this CrPC Schedule II data:\n\n{section_context}\n\n"
                        f"Answer the user's question clearly: {user_question}"
                    )
                    st.markdown(ask_groq(prompt, selected_model))
        else:
            st.warning(f"No details found for section '{section_query}'.")

with tab2:
    st.subheader("Schedule III — Ordinary Powers of Provincial Magistrates")
    st.dataframe(df_iii, use_container_width=True, hide_index=True)
