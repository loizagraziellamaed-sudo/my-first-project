

import streamlit as st
import base64

st.set_page_config(
    page_title="My Portfolio",
    page_icon="🌸",
    layout="wide"
)

# Sidebar
st.sidebar.title("🌸 My Portfolio")
st.sidebar.write("Welcome to my personal website!")

menu = st.sidebar.radio(
    "Navigation",
    ["Home", "About Me", "My Skills", "My Projects", "Contact"]
)


# Home
if menu == "Home":
    
    # Round Profile Picture
    with open("profile.png", "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode()

    st.markdown(
        f"""
        <div style="text-align: center;">
            <img src="data:image/png;base64,{encoded_image}"
            style="
                width: 180px;
                height: 180px;
                border-radius: 50%;
                object-fit: cover;
                border: 4px solid #ffffff;
            ">
        </div>
        """,
        unsafe_allow_html=True
    )

    st.title("Hello! Welcome to My Portfolio 👋")
    st.subheader("I'm an aspiring Web Developer 💻")
    st.write("Welcome to my personal portfolio website!")
    st.success("Thanks for visiting!")

# About Me
elif menu == "About Me":
    st.title("About Me")
    st.write("Hi! I'm a passionate beginner developer.")
    st.write("I enjoy learning programming and creating websites.")

# Skills
elif menu == "My Skills":
    st.title("My Skills")

# My Projects
elif menu == "My Projects":
    st.title("My Projects")