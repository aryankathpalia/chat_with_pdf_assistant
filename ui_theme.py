import streamlit as st

def apply_custom_theme():
    st.markdown("""
    <style>
        /* global */
        body {
            background-color: #f9fafb;
            color: #111;
            font-family: "Segoe UI", "Inter", sans-serif;
        }

        /* buttons */
        .stButton>button {
            background-color: #00bfa6;
            color: #fff;
            border: none;
            border-radius: 8px;
            padding: 0.5rem 1rem;
            font-weight: 500;
            transition: all 0.2s ease-in-out;
        }

        .stButton>button:hover {
            background-color: #00a68e;
            transform: translateY(-1px);
            box-shadow: 0 3px 6px rgba(0, 191, 166, 0.3);
        }

        /* text input */
        .stTextInput>div>input {
            background-color: #fff;
            color: #111;
            border-radius: 6px;
            border: 1px solid #ddd;
            transition: all 0.2s ease-in-out;
        }

        .stTextInput>div>input:focus {
            border: 1px solid #00bfa6;
            box-shadow: 0 0 5px rgba(0, 191, 166, 0.3);
        }

        /* sidebar */
        .sidebar .stFileUploader>div {
            background-color: #f4f4f4;
            border: 1px solid #ddd;
            color: #333;
            border-radius: 8px;
            padding: 0.5rem;
        }

        .sidebar .stButton>button {
            width: 100%;
        }

        .sidebar h2, .sidebar h3 {
            color: #00bfa6;
            font-weight: 600;
        }

        /* typography */
        h1, h2, h3, h4, h5, h6 {
            color: #111;
        }

        .stMarkdown {
            color: #222;
        }

        /* scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
        }
        ::-webkit-scrollbar-thumb {
            background-color: rgba(0,0,0,0.15);
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background-color: rgba(0,0,0,0.25);
        }

        /* ---------- Header Styling ---------- */
        .app-header {
            display: flex;
            align-items: center;
            justify-content: flex-start;
            gap: 1rem;
            padding: 1rem 0;
            margin-bottom: 1rem;
        }

        .app-header img {
            width: 65px;
            height: 65px;
        }

        .app-header .title {
            display: flex;
            flex-direction: column;
        }

        .app-header .name {
            font-size: 1.8rem;
            font-weight: 700;
            color: #00bfa6;
            margin-bottom: 0.1rem;
        }

        .app-header .tagline {
            font-size: 1rem;
            color: #555;
            font-weight: 400;
        }

        /* ---------- Logo Spin Animation ---------- */
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .spin-logo {
            animation: spin 3s linear infinite;
        }
                
                /* ---------- Sidebar Section Styling ---------- */
        [data-testid="stSidebar"] {
            background-color: #f8fafc !important;
            padding: 1rem 1rem 2rem 1rem !important;
        }

        .sidebar-section {
            background: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 12px;
            padding: 1rem;
            margin-bottom: 1rem;
            box-shadow: 0 2px 6px rgba(0,0,0,0.04);
        }

        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: #00bfa6 !important;
            margin-top: 1rem;
            margin-bottom: 0.5rem;
            font-weight: 600;
        }

                /* ---------- Logo + Title Styling ---------- */
        .title-container {
            text-align: center;
            margin-top: 15px;
            margin-bottom: 25px;
        }

        #main-logo {
            display: inline-block;
            vertical-align: middle;
            margin-right: 10px;
        }

        .main-title {
            display: inline-block;
            vertical-align: middle;
            font-size: 28px;
            font-weight: 700;
            color: #008B83;
            font-family: 'Poppins', sans-serif;
        }

        /* Optional: Slight fade-in for smooth UI */
        .title-container {
            animation: fadeIn 1s ease-in-out;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(-5px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
    [data-testid="stSidebar"] {
        padding-top: 0.1rem !important;
        padding-bottom: 0.1rem !important;
    }

    [data-testid="stSidebar"] .block-container {
        padding: 0 !important;
        margin: 0 !important;
    }

            </style>
    """, unsafe_allow_html=True)
