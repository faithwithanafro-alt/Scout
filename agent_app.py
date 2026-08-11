import streamlit as st
import json
import os
import asyncio
from dotenv import load_dotenv
from backboard import BackboardClient 

#Environment variables
load_dotenv()

BACKBOARD_API_KEY = os.getenv("BACKBOARD_API_KEY")
BACKBOARD_ASSISTANT_ID = os.getenv("BACKBOARD_ASSISTANT_ID")

#Scholarship DATA
with open("scholarships.json", "r") as file:
    scholarship_data= json.load(file)

#FUNCTION
async def ask_AgentScout(message):
    client = BackboardClient(api_key=BACKBOARD_API_KEY)

    response = await client.send_message(
        message,
        assistant_id=BACKBOARD_ASSISTANT_ID,
        llm_provider="openai",
        model_name="gpt-5-mini",
        memory="Auto",
        stream=False
    )

    return response.content 

def run_AgentScout(message):
    return asyncio.run(ask_AgentScout(message)) 


st.title("AgentScout Application")

st.write("")

st.write("Welcome to AgentScout! Your AI scholarship assistant!")

st.write("")

degree = st.selectbox(
    "What degree are you applying for?",
    ["Bachelor's", "Master's", "PhD"]
)

field = st.selectbox(
    "What do you want to study?",
    ["Business", "Computer Science", "Engineering", "Humanities", "Medicine", "Social Science", "Other"]
)

gpa = st.number_input(
    "What is your GPA?",
    min_value=0.0,
    max_value=4.0,
    step=0.1    
)

country = st.selectbox(
    "Where would you like to study",
    ["No preference", "UK", "China","South Korea", "Japan", "Hungary", "Australia", "Turkye", "New Zealand", "Germany", "Europe"]
)

funding_type = st.selectbox(
    "How much funding will you need?",
    ["Fully funded", "Partial funding"]
)

st.write("You selected:", degree)
st.write("You selected:", field)
st.write("GPA:", gpa )
st.write("You selected:", country)
st.write("You selected:", funding_type)

if st.button("Find Scholarships"):

    matches = []

    for scholarship in scholarship_data:

        degree_match = degree in scholarship["degree"]

        field_match = field in scholarship["field"]

        country_match = (
            country == "No preference" or 
            country == scholarship["country"]
        )

        funding_type_match = funding_type == scholarship["funding_type"]

        # Show scholarships that match degree + field+ country
        if degree_match and field_match and country_match and funding_type_match and funding_type_match:
            matches.append(scholarship)

#MATCHING POSSIBILITIES
    if matches:

        st.success("🎉 Here are scholarships that match your profile!")

        for match in matches:

            st.subheader(match["name"])

            st.write(" Country:", match["country"])
            st.write(" Degree:", ", ".join(match["degree"]))
            st.write(" Fields:", ", ".join(match["field"]))
            st.write(" Funding:", match["funding_type"])

            st.write(
                " Academic requirement:",
                match.get("academic_requirement", "Not specified")
            )

            st.write(" Official website:", match["official_url"])

            st.divider()

#SENDS MATCHING SCHOLARSHIPS TO AGENTSCOUT FOR ANALYSIS
        scholarship_summary = json.dumps(matches, indent=2)

        agent_prompt = f"""

A student has the following profile:
- Degree: {degree}
- Field: {field}
- GPA: {gpa}
- Preferred country: {country}
- Funding needed: {funding_type}

The following scholarships matched their profile:

{scholarship_summary}

Give a concise recommendation in 5 bullet points or fewer.

For the recommended scholarship, include:
- Start with Which scholarship/s appear to be the strongest from the matches and why it fits the student's profile
- Proceed to explain the remaining scholarships matched
- what students need to check before applying, they can access that through the official website links provided in the scholarship information. 

Do not repeat the full scholarship information.
Do not add unnecessary explanations.
"""

        with st.spinner("AgentScout is analyzing your matches..."):
            recommendation = run_AgentScout(agent_prompt)

        st.subheader("AgentScout's Recommendations")
        st.write(recommendation)

    else:

        st.warning("💔 No matching scholarships found.")
        

#CHAT SECTION
st.divider()

st.subheader("💬 Chat with AgentScout")

user_message = st.text_input(
    "Ask AgentScout anything about scholarships:"
)

if st.button("Send Message"):

    if user_message:

        with st.spinner("AgentScout is thinking..."):
            answer = run_AgentScout(user_message)
              
        st.write(answer)

    else:
        st.warning("Please enter a question first.")

st.divider()

st.caption("AgentScout was created by Wakisa for MLH Global Hack Week: Agents 2026.")