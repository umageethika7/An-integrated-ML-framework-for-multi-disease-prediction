import streamlit as st

# Navigation function
def navigate_to_page(page_name):
    st.session_state["current_page"] = page_name
    st.experimental_rerun()
def home_page():
    #add info about the eye disease detection system in the sidebar
    st.sidebar.image('https://cdni.iconscout.com/illustration/premium/thumb/doctor-welcoming-with-namaste-hand-gesture-illustration-download-in-svg-png-gif-file-formats--pack-healthcare-medical-illustrations-2215045.png',use_column_width=True)
    st.sidebar.markdown(
        """
        
        <p style='color: green; text-align: center;'>This web application is designed to recommeds the drugs for various problems using machine learning algorithms.</p>
        """,
        unsafe_allow_html=True
    )
    #type of eye diseases
    st.sidebar.markdown(
        """
        <h3 style='color: maroon; text-align: center;'>Types of Problems</h3>
        """,
        unsafe_allow_html=True
    )
    st.sidebar.markdown(
        """
        <ul>
            <li>Fever</li>
            <li>Cold</li>
            <li>Headache</li>
            <li>Stomach Pain</li>
            <li>Diabetes</li>
            <li>Heart Problems</li>
            <li>Eye Problems</li>
            <li>Ear Problems</li>
            <li>Throat Problems</li>
            <li>Others</li>
        </ul>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
    """
    <style>
    /* Apply background image to the main content area */
    .main {
        background-image: url("https://png.pngtree.com/background/20230411/original/pngtree-free-download-pastel-yellow-pink-purple-gold-marble-background-picture-image_2387170.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-color: rgba(255, 255, 255, 0.8);
        background-blend-mode: fill;
    }
    </style>
    """,
    unsafe_allow_html=True
    )
    st.markdown(
        """
        <div style="text-align: center; padding: 1px; background-color: rgba(78, 78, 6, 0.8); border-radius: 10px;">
            <p style="color: white; font-size: 35px;"><b>AI Powered Medical Consultation System</b></p>
        </div>
        """,
        unsafe_allow_html=True
    )
    #add image
    st.markdown(
        """
        <div style="text-align: center;">o
            <img src="https://cdni.iconscout.com/illustration/premium/thumb/virtual-doctor-session-illustration-download-in-svg-png-gif-file-formats--online-medical-consultation-advice-pack-healthcare-illustrations-7723963.png?f=webp" alt="Eye Disease Detection" style="width: 80%; height: 50%;">
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3, col4, col5,col6 = st.columns([1.5, 1, 1, 1, 1,1])
    with col2:
        if st.button("Sign In",type="primary"):
            navigate_to_page("login")
    with col5:
        if st.button("Sign Up",type="primary"):
            navigate_to_page("signup")
