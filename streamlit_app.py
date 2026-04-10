import os
import streamlit as st
from langchain_groq import ChatGroq

# -----------------------------
# API KEY
# -----------------------------
from dotenv import load_dotenv
load_dotenv()

# -----------------------------
# LLM
# -----------------------------
llm = ChatGroq(model="llama-3.1-8b-instant")

# -----------------------------
# TOOL FUNCTION
# -----------------------------
def disaster_search(query: str) -> str:
    data = {
        "flood chennai": "⚠️ Flood Alert in Chennai: Stay indoors and avoid waterlogged areas.",
        "earthquake delhi": "⚠️ Mild earthquake reported in Delhi.",
        "cyclone odisha": "⚠️ Cyclone warning in Odisha: Evacuate coastal regions.",
        "landslide himachal": "⚠️ Landslide in Himachal Pradesh: Avoid travel.",
        "heatwave india": "⚠️ Heatwave across India: Stay hydrated."
    }
    return data.get(query.lower(), "❌ No disaster data found.")

# -----------------------------
# STREAMLIT UI
# -----------------------------
st.set_page_config(page_title="Disaster Search Agent", page_icon="🌍")

st.title("🌍 Disaster Search Agent")
st.write("Ask about disasters like floods, earthquakes, cyclones, etc.")

# User input
user_input = st.text_input("🔍 Enter your query:")

# Button
if st.button("Search"):
    if user_input:
        
        # Agent logic
        if any(word in user_input.lower() for word in ["flood", "earthquake", "cyclone", "landslide", "heatwave"]):
            result = disaster_search(user_input)
        else:
            response = llm.invoke(user_input)
            result = response.content

        # Display result
        st.success(result)
    else:
        st.warning("Please enter a query")