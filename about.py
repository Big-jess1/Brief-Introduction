import streamlit as st

def app():
    st.title("Welcome to About Page")
    st.write("Welcome to the About section of the  app.")
    import streamlit as st

def app():
    st.set_page_config(layout="wide")

    
    st.markdown("""
        <style>
            .stApp {
                positive: relative;
                background-image: url("https://images.unsplash.com/photo-1545239351-ef35f43d514b?auto=format&fit=crop&w=1950&q=80");
                background-size: cover;
                background-repeat: no-repeat;
                background-attachment: fixed;
            }
                
            .stApp::before {
                content: "";
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background-color: rgba(255, 255, 255, 0.9); /* adjust transparency here */
                z-index: 0;
            }
                
            .block-container {
                position: relative;
                z-index: 1;
                color: #000000 !important;
            }
            
            
            .content-container {
                background-color: rgba(255, 255, 255, 0.95);
                padding: 3rem;
                max-width: 700px;
                margin: 5rem auto;
                border-radius: 15px;
                box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
                font-size: 1.1rem;
                line-height: 1.8;
                font-weight: bold;
                color: #000000;
            }

            .header {
                font-size: 2.5rem;
                font-weight: bold;
                text-align: center;
                margin-bottom: 2rem;
                color: #000000;
            }
        </style>
    """, unsafe_allow_html=True)

    


    
    st.markdown('<div class="header">Hello, I\'m Okolo Jessica 👋</div>', unsafe_allow_html=True)

    
    st.markdown("""
    I am a 22-year-old Architecture graduate from the **Federal University of Technology, Owerri**.

    I have a strong passion for **drawing** and **coding**. Coding has always been a way for me to relax and express creativity — especially when I understand what I’m building.

    My current focus is to pursue advanced knowledge in the fields of **Artificial Intelligence** and **Animation**. I aspire to develop expertise that enables me to make meaningful contributions to society through technology and creativity.

    My long-term goal is to further my studies by pursuing a **Master’s degree in Canada**, meet all academic requirements, and complete my degree with excellent results.

    I'm committed to continuous learning and personal growth, and I'm excited about what lies ahead on this journey.
    """)

    st.markdown('</div>', unsafe_allow_html=True)
    