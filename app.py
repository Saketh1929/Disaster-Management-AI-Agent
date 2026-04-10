import os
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
# TOOL (normal function)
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
# AGENT LOGIC
# -----------------------------
print("🌍 Disaster Search Agent Started (type 'exit' to stop)\n")

while True:
    query = input("🔍 Enter your query: ")

    if query.lower() == "exit":
        print("👋 Exiting... Stay safe!")
        break

    # Step 1: Decide if tool is needed
    if any(word in query.lower() for word in ["flood", "earthquake", "cyclone", "landslide", "heatwave"]):
        result = disaster_search(query)
        print("🤖 Response:", result)
    else:
        # Step 2: Use LLM for normal response
        response = llm.invoke(query)
        print("🤖 Response:", response.content)