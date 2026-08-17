import streamlit as st
import pandas as pd
import joblib
import sqlite3
import hashlib
from pathlib import Path


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI Student Performance Prediction",
    page_icon="🎓",
    layout="centered"
)

BASE_DIR = Path(__file__).resolve().parent


# ============================================================
# LOAD MODEL
# ============================================================

model = joblib.load(BASE_DIR / "best_model.pkl")
label_encoder = joblib.load(BASE_DIR / "label_encoder.pkl")


# ============================================================
# DATABASE
# ============================================================

DB_PATH = BASE_DIR / "users.db"


def create_database():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


create_database()


# ============================================================
# PASSWORD HASHING
# ============================================================

def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# ============================================================
# REGISTER USER
# ============================================================

def register_user(name, email, password):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO users
            (name, email, password)
            VALUES (?, ?, ?)
            """,
            (
                name,
                email,
                hash_password(password)
            )
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()


# ============================================================
# LOGIN USER
# ============================================================

def login_user(email, password):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT name
        FROM users
        WHERE email = ?
        AND password = ?
        """,
        (
            email,
            hash_password(password)
        )
    )

    user = cursor.fetchone()

    conn.close()

    return user


# ============================================================
# SESSION STATE
# ============================================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_name" not in st.session_state:
    st.session_state.user_name = ""


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 38px;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .home-description {
        text-align: center;
        font-size: 16px;
        line-height: 1.6;
        margin-bottom: 20px;
    }

    .feature-card {
        padding: 20px;
        border-radius: 15px;
        border: 1px solid rgba(128, 128, 128, 0.3);
        min-height: 170px;
        text-align: center;
    }

    .feature-card h3 {
        font-size: 20px;
    }

    .feature-card p {
        font-size: 15px;
        line-height: 1.5;
    }

    .result-box {
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        border: 1px solid rgba(128, 128, 128, 0.3);
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

def sidebar_navigation():

    with st.sidebar:

        st.title("🎓 Student System")

        st.markdown("---")

        st.write(
            f"👤 **Welcome, {st.session_state.user_name}**"
        )

        st.markdown("---")

        st.subheader("📌 Navigation")

        # HOME
        if st.button(
            "🏠 Home",
            use_container_width=True
        ):

            st.session_state.page = "home"
            st.rerun()

        # DASHBOARD
        if st.button(
            "📊 Dashboard",
            use_container_width=True
        ):

            st.session_state.page = "dashboard"
            st.rerun()

        # PREDICTION
        if st.button(
            "🔮 Prediction",
            use_container_width=True
        ):

            st.session_state.page = "prediction"
            st.rerun()

        # ANALYSIS
        if st.button(
            "📈 Analysis",
            use_container_width=True
        ):

            st.session_state.page = "analysis"
            st.rerun()

        st.markdown("---")

        # LOGOUT
        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            st.session_state.logged_in = False
            st.session_state.user_name = ""
            st.session_state.page = "home"

            st.rerun()


# ============================================================
# HOME PAGE
# ============================================================

def home_page():

    st.markdown(
        """
        <div class="main-title">
            🎓 AI Student Performance Prediction
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="subtitle">
            AI-Powered Academic Performance Analysis
        </div>
        """,
        unsafe_allow_html=True
    )

    # LOGIN / REGISTER BUTTONS
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        login_col, register_col = st.columns(2)

        with login_col:

            if st.button(
                "🔐 Login",
                use_container_width=True
            ):

                st.session_state.page = "login"
                st.rerun()

        with register_col:

            if st.button(
                "📝 Register",
                use_container_width=True
            ):

                st.session_state.page = "register"
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # DESCRIPTION

    st.markdown(
        """
        <div class="home-description">
            Welcome to the AI Student Performance Prediction System.
            This application uses machine learning to analyze student
            academic information and predict performance.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # FEATURE CARDS

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(
            """
            <div class="feature-card">
                <h3>📊 Performance Analysis</h3>
                <p>
                    Analyze important academic and personal factors
                    that influence student performance.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            """
            <div class="feature-card">
                <h3>🤖 AI Prediction</h3>
                <p>
                    Use a trained machine learning model to predict
                    student academic performance.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:

        st.markdown(
            """
            <div class="feature-card">
                <h3>📈 Insights</h3>
                <p>
                    Get useful insights to understand factors affecting
                    student performance.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )


# ============================================================
# REGISTER PAGE
# ============================================================

def register_page():

    st.title("📝 Create Account")

    st.write(
        "Create your account to access the student performance system."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    name = st.text_input(
        "Student Name",
        placeholder="Enter your full name"
    )

    email = st.text_input(
        "Email",
        placeholder="Enter your email"
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Enter your password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password",
        placeholder="Re-enter your password"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "📝 Register",
        use_container_width=True
    ):

        if not name or not email or not password or not confirm_password:

            st.error(
                "Please fill in all fields."
            )

        elif password != confirm_password:

            st.error(
                "Passwords do not match."
            )

        else:

            success = register_user(
                name,
                email,
                password
            )

            if success:

                st.success(
                    "✅ Registration successful!"
                )

                st.session_state.page = "login"

                st.rerun()

            else:

                st.error(
                    "❌ This email is already registered."
                )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "⬅ Back to Home",
        use_container_width=True
    ):

        st.session_state.page = "home"
        st.rerun()


# ============================================================
# LOGIN PAGE
# ============================================================

def login_page():

    st.title("🔐 Login")

    st.write(
        "Login to access your student performance dashboard."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    email = st.text_input(
        "Email",
        placeholder="Enter your email"
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Enter your password"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "🔐 Login",
        use_container_width=True
    ):

        user = login_user(
            email,
            password
        )

        if user:

            st.session_state.logged_in = True
            st.session_state.user_name = user[0]
            st.session_state.page = "dashboard"

            st.rerun()

        else:

            st.error(
                "❌ Invalid email or password."
            )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "📝 Create New Account",
        use_container_width=True
    ):

        st.session_state.page = "register"
        st.rerun()

    if st.button(
        "⬅ Back to Home",
        use_container_width=True
    ):

        st.session_state.page = "home"
        st.rerun()


# ============================================================
# DASHBOARD PAGE
# ============================================================

def dashboard_page():

    st.title(
        f"📊 Welcome, {st.session_state.user_name}! 👋"
    )

    st.write(
        "Welcome to your AI-powered student performance dashboard."
    )

    st.markdown("---")

    st.subheader("📌 Available Sections")

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            """
            ### 🔮 Prediction

            Enter student academic information and get
            an AI-based performance prediction.
            """
        )

        if st.button(
            "Go to Prediction →",
            use_container_width=True
        ):

            st.session_state.page = "prediction"
            st.rerun()

    with col2:

        st.info(
            """
            ### 📈 Analysis

            Understand the important factors that affect
            student academic performance.
            """
        )

        if st.button(
            "Go to Analysis →",
            use_container_width=True
        ):

            st.session_state.page = "analysis"
            st.rerun()

    st.markdown("---")

    st.subheader("🎯 System Features")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "AI Prediction",
            "Available"
        )

    with col2:

        st.metric(
            "Analysis",
            "Available"
        )

    with col3:

        st.metric(
            "User Account",
            "Active"
        )


# ============================================================
# PREDICTION PAGE
# ============================================================

def prediction_page():

    st.title(
        "🔮 Student Performance Prediction"
    )

    st.write(
        "Enter the student's academic details below."
    )

    st.markdown("---")

    attendance = st.number_input(
        "Attendance (%)",
        min_value=0.0,
        max_value=100.0,
        value=75.0
    )

    study_hours = st.number_input(
        "Study Hours",
        min_value=0.0,
        max_value=24.0,
        value=4.0
    )

    internal_marks = st.number_input(
        "Internal Marks",
        min_value=0.0,
        max_value=100.0,
        value=70.0
    )

    assignment_marks = st.number_input(
        "Assignment Marks",
        min_value=0.0,
        max_value=100.0,
        value=70.0
    )

    previous_marks = st.number_input(
        "Previous Marks",
        min_value=0.0,
        max_value=100.0,
        value=70.0
    )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "🚀 Predict Performance",
        use_container_width=True
    ):

        input_data = pd.DataFrame(
            [[
                attendance,
                study_hours,
                internal_marks,
                assignment_marks,
                previous_marks
            ]],
            columns=[
                "Attendance",
                "Study_Hours",
                "Internal_Marks",
                "Assignment-marks",
                "previous marks"
            ]
        )

        try:

            prediction = model.predict(
                input_data
            )

            result = label_encoder.inverse_transform(
                prediction
            )[0]

            st.markdown("---")

            st.subheader(
                "📊 Prediction Result"
            )

            if result == "High":

                st.success(
                    "🌟 High Performance"
                )

            elif result == "Average":

                st.info(
                    "📘 Average Performance"
                )

            else:

                st.warning(
                    "⚠️ Low Performance"
                )

            st.write(
                "**Predicted Category:**",
                result
            )

        except Exception as e:

            st.error(
                f"Prediction Error: {e}"
            )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "⬅ Back to Dashboard",
        use_container_width=True
    ):

        st.session_state.page = "dashboard"
        st.rerun()


# ============================================================
# ANALYSIS PAGE
# ============================================================

def analysis_page():

    st.title(
        "📈 Student Performance Analysis"
    )

    st.write(
        "The following factors are used by the AI model "
        "to analyze student performance."
    )

    st.markdown("---")

    # ========================================================
    # FACTOR 1
    # ========================================================

    st.subheader("📅 1. Attendance")

    st.write(
        """
        Attendance represents the percentage of classes attended
        by the student.

        Higher attendance generally indicates better participation
        in academic activities.
        """
    )

    st.progress(0.75)

    st.markdown("---")

    # ========================================================
    # FACTOR 2
    # ========================================================

    st.subheader("📚 2. Study Hours")

    st.write(
        """
        Study hours represent the amount of time a student spends
        studying outside regular classroom hours.

        Consistent study habits can contribute to improved academic
        performance.
        """
    )

    st.markdown("---")

    # ========================================================
    # FACTOR 3
    # ========================================================

    st.subheader("📝 3. Internal Marks")

    st.write(
        """
        Internal marks indicate the student's performance in
        internal examinations and assessments.
        """
    )

    st.markdown("---")

    # ========================================================
    # FACTOR 4
    # ========================================================

    st.subheader("📋 4. Assignment Marks")

    st.write(
        """
        Assignment marks represent the student's performance in
        assignments and continuous academic activities.
        """
    )

    st.markdown("---")

    # ========================================================
    # FACTOR 5
    # ========================================================

    st.subheader("🎯 5. Previous Marks")

    st.write(
        """
        Previous marks indicate the student's earlier academic
        performance and can help the model identify performance trends.
        """
    )

    st.markdown("---")

    # ========================================================
    # MODEL INFORMATION
    # ========================================================

    st.subheader("🤖 AI Model Information")

    st.write(
        """
        The system uses a trained machine learning model to classify
        student performance into categories such as High, Average,
        or Low.
        """
    )

    # Feature importance if supported by model

    if hasattr(model, "feature_importances_"):

        st.subheader("📊 Feature Importance")

        feature_names = [
            "Attendance",
            "Study Hours",
            "Internal Marks",
            "Assignment Marks",
            "Previous Marks"
        ]

        importance = model.feature_importances_

        importance_df = pd.DataFrame(
            {
                "Factor": feature_names,
                "Importance": importance
            }
        )

        importance_df = importance_df.sort_values(
            by="Importance",
            ascending=False
        )

        st.bar_chart(
            importance_df.set_index("Factor")
        )

    else:

        st.info(
            "Feature importance is not available for the selected model."
        )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "⬅ Back to Dashboard",
        use_container_width=True
    ):

        st.session_state.page = "dashboard"
        st.rerun()


# ============================================================
# PAGE ROUTING
# ============================================================
# ============================================================
# PAGE ROUTING
# ============================================================

if not st.session_state.logged_in:

    if st.session_state.page == "home":
        home_page()

    elif st.session_state.page == "register":
        register_page()

    elif st.session_state.page == "login":
        login_page()

    else:
        st.session_state.page = "home"
        st.rerun()

else:

    # Show sidebar after login
    sidebar_navigation()

    if st.session_state.page == "home":
        home_page()

    elif st.session_state.page == "dashboard":
        dashboard_page()

    elif st.session_state.page == "prediction":
        prediction_page()

    elif st.session_state.page == "analysis":
        analysis_page()

    else:
        st.session_state.page = "dashboard"
        st.rerun()
