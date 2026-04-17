import streamlit as st
import os
import zipfile
import io
from openai import OpenAI
from groq import Groq

st.set_page_config(page_title="ViralShortsAI 🧠🚀", page_icon="📱", layout="wide")

st.title("📱 ViralShortsAI: Brainrot Shorts Generator 🚀")
st.markdown("Generate 20 viral short ideas, full 15-60s scripts, thumbnail prompts, audio suggestions, and captions in seconds!")

# Sidebar for API keys and settings
st.sidebar.header("⚙️ Settings")
api_provider = st.sidebar.selectbox("Select API Provider", ["Groq (Llama-3)", "OpenAI"])
api_key = st.sidebar.text_input("Enter your API Key", type="password")

if not api_key:
    st.sidebar.warning("⚠️ Please enter an API key to proceed.")

# Main app
st.header("🎯 Choose Your Niche")
niche_options = [
    "Fitness for Gamers 🎮💪", 
    "Delhi Street Food Hacks 🍛🔥", 
    "Tech Gadgets under $50 💻💸", 
    "ADHD Productivity 🧠⏳", 
    "Custom Niche ✍️"
]
selected_niche = st.selectbox("Select a Niche", niche_options)

if selected_niche == "Custom Niche ✍️":
    niche = st.text_input("Enter your custom niche:")
else:
    # Remove emoji for the prompt
    niche = " ".join(selected_niche.split(" ")[0:-1])

generate_btn = st.button("🔥 Generate All Viral Content 🔥", use_container_width=True)

def generate_content(prompt, provider, key):
    if provider == "Groq (Llama-3)":
        client = Groq(api_key=key)
        # Using a fast and capable Llama-3 model on Groq
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.3-70b-versatile",
        )
        return response.choices[0].message.content
    else:
        client = OpenAI(api_key=key)
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="gpt-3.5-turbo",
        )
        return response.choices[0].message.content

if generate_btn:
    if not api_key:
        st.error("Please enter your API key in the sidebar.")
    elif not niche:
        st.error("Please specify a niche.")
    else:
        with st.spinner(f"🧠 Cooking up brainrot for '{niche}'..."):
            try:
                # Prompt design
                system_prompt = f"""
You are an expert TikTok/Reels/Shorts viral content strategist specializing in Gen-Z/Brainrot style content.
Generate a comprehensive viral pack for the niche: "{niche}".

Output EXACTLY in this format:

## 🤯 20 Viral Short Video Ideas
(List 20 high-retention, controversial, or highly relatable hooks/ideas)

## 📜 3 Full 15-60 Second Scripts
(Provide 3 detailed scripts for the best ideas above. Include Hook, Body, and Call To Action. Mention visual cues and pacing.)

## 🎨 10 Midjourney/Flux Thumbnail Prompts
(Provide 10 detailed image generation prompts for thumbnails. High contrast, hyper-realistic, vivid colors, attention-grabbing.)

## 🎵 Trending Audio Suggestions
(Describe the type of trending audio, sound effects, or specific TikTok sound styles to use)

## 🏷️ Caption & Hashtag Packs
(Provide 3 options for captions with SEO-optimized and viral hashtags)
"""
                
                generated_text = generate_content(system_prompt, api_provider, api_key)
                
                st.success("✅ Content Generated Successfully!")
                
                # Display content
                st.markdown(generated_text)
                
                # Create ZIP file for download
                zip_buffer = io.BytesIO()
                with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
                    zip_file.writestr(f"{niche.replace(' ', '_')}_viral_pack.txt", generated_text)
                
                st.download_button(
                    label="📦 Download Full Pack (ZIP)",
                    data=zip_buffer.getvalue(),
                    file_name="viral_shorts_pack.zip",
                    mime="application/zip",
                    use_container_width=True
                )
                
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
