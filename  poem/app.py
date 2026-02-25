import streamlit as st
import openai
import re

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Soft GPT - Poem Generator",
    page_icon="📝",
    layout="centered"
)

st.title("📝 Soft Version of ChatGPT")
st.subheader("AI English Poem Generator")

# ----------------------------
# ENTER YOUR OPENAI API KEY
# ----------------------------
openai.api_key = st.secrets.get("OPENAI_API_KEY")

# ----------------------------
# FUNCTION: ANALYZE USER COMMAND
# ----------------------------
def analyze_command(command):
    tone = "neutral"
    style = "modern"
    length = "medium"
    theme = "life"

    # Tone detection
    if re.search(r"romantic|love", command, re.IGNORECASE):
        tone = "romantic"
    elif re.search(r"sad|melancholy", command, re.IGNORECASE):
        tone = "sad"
    elif re.search(r"happy|joyful", command, re.IGNORECASE):
        tone = "happy"

    # Style detection
    if re.search(r"shakespeare", command, re.IGNORECASE):
        style = "Shakespearean"
    elif re.search(r"haiku", command, re.IGNORECASE):
        style = "haiku"
    elif re.search(r"free verse", command, re.IGNORECASE):
        style = "free verse"

    # Length detection
    if re.search(r"short", command, re.IGNORECASE):
        length = "short"
    elif re.search(r"long", command, re.IGNORECASE):
        length = "long"

    # Theme extraction (simple example)
    theme_match = re.search(r"about (.+)", command, re.IGNORECASE)
    if theme_match:
        theme = theme_match.group(1)

    return tone, style, length, theme


# ----------------------------
# FUNCTION: GENERATE POEM
# ----------------------------
def generate_poem(command):
    tone, style, length, theme = analyze_command(command)

    prompt = f"""
    Write a {length} English poem in {style} style.
    Tone should be {tone}.
    The poem should be about {theme}.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a creative English poet."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.9,
        max_tokens=500
    )

    return response['choices'][0]['message']['content']


# ----------------------------
# USER INPUT
# ----------------------------
user_input = st.text_input("Enter your command:", placeholder="Write a romantic poem about moonlight in Shakespearean style")

if st.button("Generate Poem"):
    if user_input:
        with st.spinner("Analyzing and creating poem... ✨"):
            poem = generate_poem(user_input)

        st.markdown("### 📜 Generated Poem:")
        st.write(poem)
    else:
        st.warning("Please enter a command first!")