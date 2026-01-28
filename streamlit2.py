import streamlit as st

# Page config
st.set_page_config(page_title="Welcome", page_icon="🌟")

# Sidebar
st.sidebar.title("Navigation")
menu = st.sidebar.radio("Go to", ["Myself", "Skills", "Projects", "Contact"])

# Home
if menu == "Myself":
    st.title("I am keerthi")
    st.subheader("UG student")
    st.write("Welcome to my Streamlit portfolio!")

# About
elif menu == "Skills":
    st.header("📌 About Me")
    st.write("""
    - Python  
    - C
    - Java  
    """)

# Projects
elif menu == "Projects":
    st.header("🛠 Projects")
    st.write("🔹 Student Feedback System")
    st.write("🔹 Travel Content App")
    st.write("🔹 GitHub Portfolio Website")

# Contact
elif menu == "Contact":
    st.header("📞 Contact Me")
    email = st.text_input("Enter your email")
    msg = st.text_area("Your message")

    if st.button("Send"):
        st.success("Message sent successfully ✅")
        