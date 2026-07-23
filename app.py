import streamlit as st
import pandas as pd

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Interior Designer",
    page_icon="🏠",
    layout="wide"
)


# ============================================================
# LOAD DATASET
# ============================================================

df = pd.read_csv("cleaned_data.csv")


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

/* ---------------- MAIN BACKGROUND ---------------- */

.stApp {
    background: linear-gradient(
        135deg,
        #FFF5F0 0%,
        #F8F0FF 50%,
        #EEF8FF 100%
    );
}


/* ---------------- TITLE ---------------- */

.title {
    text-align: center;
    font-size: 52px;
    font-weight: 800;
    background: linear-gradient(
        90deg,
        #FF6B6B,
        #845EC2,
        #00C9A7
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 5px;
}


.subtitle {
    text-align: center;
    font-size: 21px;
    color: #5D536B;
    margin-bottom: 30px;
}


/* ---------------- SIDEBAR ---------------- */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #FFF0F5,
        #F2ECFF
    );
}


[data-testid="stSidebar"] h2 {
    color: #6C4AB6;
}


/* ---------------- RESULT HEADER ---------------- */

.result-header {
    text-align: center;
    font-size: 36px;
    font-weight: 800;
    color: #493657;
    margin-top: 25px;
    margin-bottom: 25px;
}


/* ---------------- CARDS ---------------- */

.card {
    padding: 28px;
    border-radius: 25px;
    margin: 12px 0px;
    min-height: 180px;

    background: rgba(255, 255, 255, 0.75);

    backdrop-filter: blur(12px);

    box-shadow:
        0px 10px 30px rgba(90, 70, 120, 0.15);

    border: 1px solid rgba(255,255,255,0.8);

    transition: transform 0.3s ease;
}


.card:hover {
    transform: translateY(-6px);
}


/* ---------------- CARD TITLES ---------------- */

.card-title {
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 15px;
}


.furniture-title {
    color: #E85D75;
}


.color-title {
    color: #8E5CC7;
}


.light-title {
    color: #E6A400;
}


.budget-title {
    color: #00A889;
}


/* ---------------- CARD CONTENT ---------------- */

.card-content {
    font-size: 18px;
    color: #4A4458;
    line-height: 1.7;
}


/* ---------------- COLOR PREVIEW ---------------- */

.color-preview {
    padding: 14px;
    border-radius: 15px;
    background: linear-gradient(
        90deg,
        #F5E6D3,
        #FFFFFF,
        #D8D8D8
    );

    text-align: center;
    font-weight: 700;
    color: #51445F;
    margin-top: 15px;
}


/* ---------------- DESIGN CONCEPT ---------------- */

.concept {
    padding: 30px;
    border-radius: 25px;

    background: linear-gradient(
        135deg,
        #FFF0F5,
        #F0E9FF,
        #E6FAF5
    );

    box-shadow:
        0px 8px 25px rgba(90, 70, 120, 0.15);

    border-left: 7px solid #845EC2;

    font-size: 18px;
    color: #493657;

    line-height: 1.8;
}


/* ---------------- BUTTON ---------------- */

.stButton > button {

    width: 100%;

    border-radius: 15px;

    padding: 14px;

    font-size: 18px;

    font-weight: 700;

    color: white;

    background: linear-gradient(
        90deg,
        #FF6B6B,
        #845EC2
    );

    border: none;

    transition: all 0.3s ease;

}


.stButton > button:hover {

    transform: scale(1.03);

    box-shadow:
        0px 8px 20px rgba(132, 94, 194, 0.4);

}


/* ---------------- METRIC CARDS ---------------- */

[data-testid="stMetric"] {

    background: rgba(255,255,255,0.75);

    padding: 18px;

    border-radius: 18px;

    box-shadow:
        0px 5px 15px rgba(90,70,120,0.1);

}


/* ---------------- FOOTER ---------------- */

.footer {

    text-align: center;

    color: #766A82;

    font-size: 15px;

    margin-top: 40px;

}

</style>
""", unsafe_allow_html=True)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="title">🏠 AI Interior Designer ✨</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    '✨ Transform your space into a beautiful dream home with AI-powered recommendations ✨'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown("## 🎯 Design Your Dream Room")

st.sidebar.write(
    "Enter your requirements and let our AI recommend "
    "the perfect interior design!"
)


room_type = st.sidebar.selectbox(
    "🏠 Room Type",
    sorted(df["Room"].unique())
)


room_size = st.sidebar.number_input(
    "📐 Room Size (sq.ft.)",
    min_value=50,
    max_value=1000,
    value=150,
    step=10
)


style = st.sidebar.selectbox(
    "🎨 Interior Style",
    sorted(df["Style"].unique())
)


budget = st.sidebar.number_input(
    "💰 Your Budget (₹)",
    min_value=10000,
    max_value=1000000,
    value=100000,
    step=5000
)


# ============================================================
# RECOMMENDATION FUNCTION
# ============================================================

def generate_design(room_type, room_size, style, budget):

    # Filter based on Room and Style

    recommendations = df[
        (df["Room"].astype(str).str.strip().str.lower()
         == room_type.strip().lower()) &

        (df["Style"].astype(str).str.strip().str.lower()
         == style.strip().lower())
    ].copy()


    if recommendations.empty:

        return None


    # Convert columns to numeric

    recommendations["Size_sqft"] = pd.to_numeric(
        recommendations["Size_sqft"],
        errors="coerce"
    )


    recommendations["Cost_INR"] = pd.to_numeric(
        recommendations["Cost_INR"],
        errors="coerce"
    )


    # Remove missing values

    recommendations = recommendations.dropna(
        subset=[
            "Size_sqft",
            "Cost_INR"
        ]
    )


    if recommendations.empty:

        return None


    # Find closest room size

    recommendations["Size_Difference"] = abs(
        recommendations["Size_sqft"]
        - room_size
    )


    # Filter according to budget

    budget_recommendations = recommendations[
        recommendations["Cost_INR"] <= budget
    ]


    if not budget_recommendations.empty:

        result = budget_recommendations.sort_values(
            "Size_Difference"
        ).iloc[0]

    else:

        result = recommendations.sort_values(
            "Size_Difference"
        ).iloc[0]


    # Budget category

    if budget < 50000:

        budget_category = "💚 Budget Friendly"

    elif budget < 150000:

        budget_category = "💙 Mid Range"

    else:

        budget_category = "💎 Premium Design"


    return (

        result["Furniture"],

        result["Color"],

        result["Lighting"],

        result["Cost_INR"],

        result["Size_sqft"],

        budget_category

    )


# ============================================================
# GENERATE DESIGN BUTTON
# ============================================================

if st.sidebar.button(
    "✨ Generate My Dream Room"
):


    result = generate_design(

        room_type,

        room_size,

        style,

        budget

    )


    if result is not None:


        furniture, colors, lighting, cost, recommended_size, budget_category = result


        # Celebration

        st.balloons()


        st.success(
            "🎉 Your Personalized AI Interior Design Is Ready!"
        )


        # ====================================================
        # ROOM SUMMARY
        # ====================================================

        st.markdown(
            '<div class="result-header">'
            '🏡 Your Dream Room'
            '</div>',
            unsafe_allow_html=True
        )


        col1, col2, col3, col4 = st.columns(4)


        with col1:

            st.metric(
                "🏠 Room",
                room_type
            )


        with col2:

            st.metric(
                "📐 Room Size",
                f"{room_size} sq.ft."
            )


        with col3:

            st.metric(
                "🎨 Style",
                style
            )


        with col4:

            st.metric(
                "💰 Your Budget",
                f"₹{budget:,}"
            )


        st.write("")


        # ====================================================
        # RECOMMENDATION CARDS
        # ====================================================

        st.markdown(
            '<div class="result-header">'
            '✨ Your Personalized Recommendations'
            '</div>',
            unsafe_allow_html=True
        )


        # ---------------- ROW 1 ----------------

        col1, col2 = st.columns(2)


        # Furniture

        with col1:

            st.markdown(
                f"""
                <div class="card">

                <div class="card-title furniture-title">
                🛋️ Recommended Furniture
                </div>

                <div class="card-content">
                ✨ {furniture}
                </div>

                </div>
                """,
                unsafe_allow_html=True
            )


        # Colors

        with col2:

            st.markdown(
                f"""
                <div class="card">

                <div class="card-title color-title">
                🎨 Recommended Room Colors
                </div>

                <div class="card-content">
                🌈 {colors}

                <div class="color-preview">
                🎨 Your Perfect Color Palette
                </div>

                </div>

                </div>
                """,
                unsafe_allow_html=True
            )


        # ---------------- ROW 2 ----------------

        col1, col2 = st.columns(2)


        # Lighting

        with col1:

            st.markdown(
                f"""
                <div class="card">

                <div class="card-title light-title">
                💡 Recommended Lighting
                </div>

                <div class="card-content">
                ✨ {lighting}

                <br><br>

                💫 Create a warm and welcoming atmosphere
                with the perfect lighting combination.

                </div>

                </div>
                """,
                unsafe_allow_html=True
            )


        # Budget

        with col2:

            st.markdown(
                f"""
                <div class="card">

                <div class="card-title budget-title">
                💰 Budget & Cost
                </div>

                <div class="card-content">

                💎 Design Category:
                <b>{budget_category}</b>

                <br><br>

                🏷️ Estimated Cost:
                <b>₹{cost:,.0f}</b>

                <br><br>

                📐 Closest Matching Room:
                <b>{recommended_size:.0f} sq.ft.</b>

                </div>

                </div>
                """,
                unsafe_allow_html=True
            )


        # ====================================================
        # BUDGET STATUS
        # ====================================================

        st.write("")


        if cost <= budget:

            st.success(
                f"✅ Great choice! This design fits within "
                f"your budget by ₹{budget - cost:,.0f}."
            )

        else:

            st.warning(
                f"⚠️ This design exceeds your budget by "
                f"₹{cost - budget:,.0f}."
            )


        # ====================================================
        # AI DESIGN CONCEPT
        # ====================================================

        st.markdown(
            '<div class="result-header">'
            '🌟 AI Design Concept'
            '</div>',
            unsafe_allow_html=True
        )


        st.markdown(
            f"""
            <div class="concept">

            🏠 Your <b>{style}</b> style
            <b>{room_type}</b> is designed for a
            <b>{room_size} sq.ft.</b> space.

            <br><br>

            🛋️ The recommended furniture includes
            <b>{furniture}</b>.

            <br><br>

            🎨 The selected color theme is
            <b>{colors}</b>.

            <br><br>

            💡 To complete the atmosphere,
            <b>{lighting}</b> is recommended.

            <br><br>

            💰 The estimated project cost is
            <b>₹{cost:,.0f}</b>.

            <br><br>

            ✨ Together, these elements create a
            beautiful and personalized interior
            that matches your style and budget.

            </div>
            """,
            unsafe_allow_html=True
        )


    else:

        st.error(
            "😔 No matching design was found. "
            "Please try another room type or style."
        )


else:

    st.markdown(
        """
        <div class="concept">

        👈 <b>Ready to design your dream room?</b>

        <br><br>

        Select your 🏠 room type,
        📐 room size,
        🎨 interior style and
        💰 budget from the sidebar.

        <br><br>

        Then click
        <b>✨ Generate My Dream Room</b>
        to discover your personalized interior recommendations!

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
    🏠 AI Interior Designer | ✨ Design Your Space, Your Way
    </div>
    """,
    unsafe_allow_html=True
)