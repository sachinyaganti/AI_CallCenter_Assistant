import streamlit as st

from utils.file_loader import extract_text
from utils.text_cleaner import clean_text, get_statistics

from backend.summarizer import summarize_call

# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------

st.set_page_config(
    page_title="AI Call Center Assistant",
    page_icon="📞",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------------
# Custom CSS
# -------------------------------------------------------

st.markdown("""
<style>

.main-title{
    font-size:42px;
    font-weight:bold;
    color:#2563EB;
}

.subtitle{
    color:gray;
    font-size:18px;
}

.block{

    border:1px solid #dddddd;

    padding:15px;

    border-radius:10px;

    margin-bottom:15px;

}

.metric-box{

    background:#F5F5F5;

    padding:10px;

    border-radius:10px;

}

/* ---------- Analyze Button ---------- */

.stButton > button {

    width: 100%;

    height: 60px;

    border: none;

    border-radius: 15px;

    background: linear-gradient(135deg,#2563EB,#06B6D4);

    color: white;

    font-size: 20px;

    font-weight: bold;

    transition: all .3s ease;

    box-shadow: 0px 8px 20px rgba(37,99,235,.35);

}

.stButton > button:hover {

    transform: translateY(-3px);

    background: linear-gradient(135deg,#1D4ED8,#0891B2);

    box-shadow: 0px 15px 30px rgba(37,99,235,.45);

}

.stButton > button:active {

    transform: scale(.98);

}
            
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------
# Header
# -------------------------------------------------------

st.markdown(
    "<div class='main-title'>📞 AI Call Center Assistant</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>AI Powered Call Summarization & Next Best Action Recommendation</div>",
    unsafe_allow_html=True
)

st.divider()



# -------------------------------------------------------
# Upload Section
# -------------------------------------------------------

left, right = st.columns([4,1])

with left:

    uploaded_file = st.file_uploader(
        "📂 Upload Transcript",
        type=["txt","pdf","docx"]
    )

with right:

    st.write("")
    st.write("")

    analyze = st.button(
        "🚀 Analyze",
        use_container_width=True,
        type="primary"
    )

raw_text = ""

cleaned_text = ""

result = None

# -------------------------------------------------------
# File Processing
# -------------------------------------------------------

if uploaded_file:

    try:

        raw_text = extract_text(uploaded_file)

        cleaned_text = clean_text(raw_text)

        st.success("✅ Transcript uploaded successfully!")

        st.divider()

        # --------------------------------------------
        # Transcript Display
        # --------------------------------------------

        left, right = st.columns(2)

        with left:

            st.subheader("📄 Original Transcript")

            st.text_area(
                "Original Transcript",
                raw_text,
                height=350
            )

        with right:

            st.subheader("✨ Clean Transcript")

            st.text_area(
                "Clean Transcript",
                cleaned_text,
                height=350
            )

        st.divider()

        # --------------------------------------------
        # Statistics
        # --------------------------------------------

        stats = get_statistics(cleaned_text)

        st.subheader("📊 Transcript Statistics")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric(
                "Characters",
                stats["characters"]
            )

        with c2:
            st.metric(
                "Words",
                stats["words"]
            )

        with c3:
            st.metric(
                "Lines",
                stats["lines"]
            )

        with c4:
            st.metric(
                "Sentences",
                stats["sentences"]
            )

    except Exception as e:

        st.error(f"Error reading file:\n{e}")

st.divider()

# -------------------------------------------------------
# AI Output Dashboard
# -------------------------------------------------------

st.header("🤖 AI Analysis")

left, right = st.columns(2)

# -------------------------------

with left:

    st.subheader("📄 Call Summary")

    summary_box = st.empty()

    summary_box.info(
        "Summary will appear here."
    )

# -------------------------------

with right:

    st.subheader("😊 Customer Sentiment")

    sentiment_box = st.empty()

    sentiment_box.info(
        "Sentiment will appear here."
    )

st.divider()

left, right = st.columns(2)

# -------------------------------

with left:

    st.subheader("⚠️ Key Issues")

    issues_box = st.empty()

    issues_box.info(
        "Detected issues will appear here."
    )

# -------------------------------

with right:

    st.subheader("📋 Action Items")

    actions_box = st.empty()

    actions_box.info(
        "Recommended actions will appear here."
    )

st.divider()

intent_box = st.empty()

priority_box = st.empty()

# -------------------------------------------------------
# Analyze Call
# -------------------------------------------------------

if analyze:

    if uploaded_file is None:

        st.warning("⚠️ Please upload a transcript first.")

    else:

        try:

            with st.spinner("🤖 AI is analyzing your transcript..."):
                progress = st.progress(0)

                status = st.empty()

                status.info("📄 Reading transcript...")

                progress.progress(20)

                status.info("🧹 Cleaning transcript...")

                progress.progress(40)

                status.info("🧠 Sending to Groq AI...")

                progress.progress(70)

                result = summarize_call(cleaned_text)

                status.info("📊 Preparing report...")

                progress.progress(100)

                status.success("✅ Analysis Completed!")

                progress.empty()


            # ------------------------------------------
            # Summary
            # ------------------------------------------

            summary_box.success(
                result.get("summary", "No summary generated.")
            )

            # ------------------------------------------
            # Sentiment
            # ------------------------------------------

            sentiment = result.get("sentiment", "Unknown")

            if sentiment.lower() == "positive":
                sentiment_box.success(sentiment)

            elif sentiment.lower() == "negative":
                sentiment_box.error(sentiment)

            else:
                sentiment_box.warning(sentiment)

            # ------------------------------------------
            # Key Issues
            # ------------------------------------------

            issues = result.get("key_issues", [])

            if len(issues) == 0:

                issues_box.info("No issues detected.")

            else:

                issues_text = ""

                for issue in issues:
                    issues_text += f"• {issue}\n"

                issues_box.success(issues_text)

            # ------------------------------------------
            # Action Items
            # ------------------------------------------

            actions = result.get("action_items", [])

            if len(actions) == 0:

                actions_box.info("No action items.")

            else:

                action_text = ""

                for action in actions:
                    action_text += f"• {action}\n"

                actions_box.success(action_text)

            # ------------------------------------------
            # Customer Intent
            # ------------------------------------------

            st.divider()

            st.subheader("🎯 Customer Intent")

            intent_box.info(
                result.get(
                    "customer_intent",
                    "Not Available"
                )
            )

            # ------------------------------------------
            # Priority
            # ------------------------------------------

            st.subheader("🚨 Priority")

            priority = result.get(
                "priority",
                "Unknown"
            )

            if priority.lower() == "high":

                priority_box.error(priority)

            elif priority.lower() == "medium":

                priority_box.warning(priority)

            else:

                priority_box.success(priority)

            # ------------------------------------------
            # Download JSON
            # ------------------------------------------

            import json

            st.divider()

            st.download_button(

                label="📥 Download AI Analysis",

                data=json.dumps(
                    result,
                    indent=4
                ),

                file_name="call_analysis.json",

                mime="application/json"

            )

            st.balloons()
            st.success("🎉 AI Analysis Completed Successfully!")

        except Exception as e:

            st.error(f"AI Error:\n\n{str(e)}")