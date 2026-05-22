import streamlit as st
import time
import pandas as pd
import random
from PIL import Image
import matplotlib.pyplot as plt

from resume_parser import (
    extract_text_from_pdf,
    extract_text_from_docx,
    extract_skills,
    extract_name,
    extract_email,
    extract_hobbies
)
from matcher import load_jobs, match_jobs


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SMART CV ANALYZER",
    page_icon="📄",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

/* 🔥 UPLOAD TEXT COLOR = BLACK (your request) */
.stFileUploader label {
    color: black !important;
}

.stFileUploader, 
.stFileUploader * {
    color: black !important;
}

/* Cards */
.card {
    background: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
}

/* Skills */
.skill {
    background: #00c6ff;
    color: white;
    padding: 5px 10px;
    border-radius: 8px;
    margin: 3px;
    display: inline-block;
}

/* Score badge */
.score {
    background: #28a745;
    padding: 5px 10px;
    border-radius: 6px;
    font-weight: bold;
}

/* Button */
.stButton>button {
    background: linear-gradient(90deg, #00c6ff, #0072ff);
    color: white;
    border-radius: 10px;
    font-weight: bold;
}

hr {
    border: 1px solid rgba(255,255,255,0.2);
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
col1, col2 = st.columns([1, 3])

with col1:
    img = Image.open("image.png")
    st.image(img, width=160)

with col2:
    st.title("📑 CV INTELLECT")
    st.write("Resume Screening & Job Matching System")

st.markdown("<hr>", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------
st.sidebar.title("🧭 Navigation")
choice = st.sidebar.radio("Select Role", ["👤 User"])


# ---------------- USER SECTION ----------------
if choice == "👤 User":

    st.subheader("📤 Upload Your Resume")

    uploaded_files = st.file_uploader(
        "Upload PDF or DOCX files",
        type=["pdf", "docx"],
        accept_multiple_files=True
    )

    if uploaded_files:

        st.success(f"✅ {len(uploaded_files)} resume(s) uploaded")

        progress = st.progress(0)
        all_results = []
        jobs = load_jobs()

        # ---------------- PROCESS FILES ----------------
        for i, file in enumerate(uploaded_files):
            progress.progress((i + 1) / len(uploaded_files))
            time.sleep(0.5)

            if file.name.endswith(".pdf"):
                text = extract_text_from_pdf(file)
            else:
                text = extract_text_from_docx(file)

            skills = extract_skills(text)
            name = extract_name(text)
            email = extract_email(text)
            hobbies = extract_hobbies(text)

            matches = match_jobs(skills, jobs)
            score = sum([m['score'] for m in matches]) / len(matches) if matches else 0

            all_results.append({
                "filename": file.name,
                "name": name,
                "email": email,
                "hobbies": hobbies,
                "skills": skills,
                "match_score": score,
                "matches": matches
            })

        # Sort results
        all_results = sorted(all_results, key=lambda x: x["match_score"], reverse=True)

        st.markdown("<hr>", unsafe_allow_html=True)
        st.subheader("🏆 Ranked Results")

        # ---------------- DISPLAY RESULTS ----------------
        for result in all_results:

            st.markdown(f"""
            <div class="card">
                <h3>{result['filename']} 
                <span class="score">Score: {result['match_score']:.2f}%</span></h3>

                <p><b>Name:</b> {result['name']}</p>
                <p><b>Email:</b> {result['email']}</p>
                <p><b>Hobbies:</b> {result['hobbies']}</p>
            """, unsafe_allow_html=True)

            # Skills
            st.write("**🛠 Skills:**")
            st.markdown(
                " ".join([f"<span class='skill'>{s}</span>" for s in result["skills"]]),
                unsafe_allow_html=True
            )

            # Jobs
            st.write("**💼 Top Matches:**")
            for job in result["matches"][:3]:
                st.markdown(f"""
                <div class="card">
                    <b>{job['title']}</b><br>
                    Score: {job['score']}%<br>
                    Skills: {", ".join(job['matched_skills'])}
                </div>
                """, unsafe_allow_html=True)

            # Chart
            st.write("**📊 Skill Analysis**")
            df = pd.DataFrame({
                "Skill": result["skills"],
                "Score": [random.randint(60, 100) for _ in result["skills"]]
            })

            fig, ax = plt.subplots()
            ax.barh(df["Skill"], df["Score"], color="#00c6ff")
            ax.invert_yaxis()
            st.pyplot(fig)

            # Download
            summary = f"""
Name: {result['name']}
Email: {result['email']}
Skills: {', '.join(result['skills'])}
Top Job: {result['matches'][0]['title'] if result['matches'] else 'N/A'}
"""

            st.download_button(
                "📥 Download Summary",
                summary,
                file_name=f"{result['filename']}_summary.txt"
            )

            st.markdown("</div>", unsafe_allow_html=True)
            st.markdown("<hr>", unsafe_allow_html=True)

        # ---------------- LEARNING RESOURCES ----------------
        st.subheader("📚 Learning Resources")

        top = all_results[0] if all_results else None

        if top:
            skills = [s.lower() for s in top["skills"]]

            if "python" in skills:
                st.markdown("### 🐍 Python")
                st.markdown("- https://www.youtube.com/watch?v=_uQrJ0TkZlc")

            if "machine learning" in skills:
                st.markdown("### 🤖 Machine Learning")
                st.markdown("- https://www.youtube.com/watch?v=GwIo3gDZCVQ")

            if "sql" in skills:
                st.markdown("### 🗄️ SQL")
                st.markdown("- https://www.youtube.com/watch?v=HXV3zeQKqGY")

            st.markdown("### 🎯 Career Growth")
#             st.markdown("""
# - Resume Building Tips  
# - Interview Preparation  
# - Communication Skills  
# """)
            st.markdown("""
### 🎥 Resume Building & Interview Prep Videos

1. [How to Write a Resume | For Freshers & Experienced People](https://www.youtube.com/watch?v=y8YH0Qbu5h4)
2. [Best Resume Template for Freshers](https://www.youtube.com/watch?v=CkHx95MzUOY)
3. [Resume That Guarantees Interviews](https://www.youtube.com/watch?v=PAthQKLhBTs)

### 💼 Interview Articles
- [Mastering the Interview Process](https://www.how2become.com/blog/mastering-the-interview-process-interview-preparation-tips/)
""")

# ---------------- ADMIN ----------------
else:
    st.warning("🔒 Admin Panel Coming Soon")



# import streamlit as st
# import time
# import pandas as pd
# from PIL import Image

# from resume_parser import (
#     extract_text_from_pdf,
#     extract_text_from_docx,
#     extract_skills,
#     extract_name,
#     extract_email,
#     extract_hobbies
# )
# from matcher import load_jobs, match_jobs


# # ---------------- PAGE CONFIG ----------------
# st.set_page_config(
#     page_title="SMART CV ANALYZER",
#     page_icon="📄",
#     layout="wide"
# )

# # ---------------- CSS (MODERN UI) ----------------
# st.markdown("""
# <style>

# /* Background */
# .stApp {
#     background: linear-gradient(135deg, #141E30, #243B55);
#     color: white;
#     font-family: 'Segoe UI';
# }

# /* Upload text BLACK */
# .stFileUploader label,
# .stFileUploader * {
#     color: black !important;
# }

# /* Glass Card */
# .card {
#     background: rgba(255,255,255,0.08);
#     backdrop-filter: blur(12px);
#     padding: 25px;
#     border-radius: 18px;
#     margin-bottom: 20px;
#     box-shadow: 0px 8px 25px rgba(0,0,0,0.3);
# }

# /* Skill Chips */
# .skill {
#     display: inline-block;
#     padding: 6px 14px;
#     margin: 4px;
#     border-radius: 20px;
#     background: linear-gradient(90deg, #00c6ff, #0072ff);
#     font-size: 13px;
#     font-weight: 500;
# }

# /* Score Badge */
# .score {
#     float: right;
#     background: linear-gradient(90deg, #00ff87, #60efff);
#     padding: 6px 14px;
#     border-radius: 12px;
#     color: black;
#     font-weight: bold;
# }

# /* Section Titles */
# .section-title {
#     font-size: 18px;
#     margin-top: 15px;
#     margin-bottom: 10px;
#     color: #00c6ff;
# }

# /* Progress bar */
# .stProgress > div > div {
#     background-color: #00c6ff;
# }

# /* Buttons */
# .stButton>button {
#     background: linear-gradient(90deg, #00c6ff, #0072ff);
#     color: white;
#     border-radius: 10px;
#     font-weight: bold;
# }

# </style>
# """, unsafe_allow_html=True)


# # ---------------- HEADER ----------------
# col1, col2 = st.columns([1, 4])

# with col1:
#     img = Image.open("image.png")
#     st.image(img, width=140)

# with col2:
#     st.markdown("## 📑 CV INTELLECT")
#     st.write("### AI Resume Analyzer & Job Matcher")

# st.markdown("---")


# # ---------------- FILE UPLOAD ----------------
# st.subheader("📤 Upload Resume")

# uploaded_files = st.file_uploader(
#     "Upload PDF or DOCX",
#     type=["pdf", "docx"],
#     accept_multiple_files=True
# )

# # ---------------- PROCESS ----------------
# if uploaded_files:

#     st.success(f"{len(uploaded_files)} Resume(s) Uploaded Successfully")

#     progress = st.progress(0)
#     jobs = load_jobs()
#     all_results = []

#     for i, file in enumerate(uploaded_files):
#         progress.progress((i + 1) / len(uploaded_files))
#         time.sleep(0.3)

#         if file.name.endswith(".pdf"):
#             text = extract_text_from_pdf(file)
#         else:
#             text = extract_text_from_docx(file)

#         skills = extract_skills(text)
#         name = extract_name(text)
#         email = extract_email(text)
#         hobbies = extract_hobbies(text)

#         matches = match_jobs(skills, jobs)
#         score = sum([m['score'] for m in matches]) / len(matches) if matches else 0

#         all_results.append({
#             "filename": file.name,
#             "name": name,
#             "email": email,
#             "hobbies": hobbies,
#             "skills": skills,
#             "match_score": score,
#             "matches": matches
#         })

#     # Sort by score
#     all_results = sorted(all_results, key=lambda x: x["match_score"], reverse=True)

#     st.markdown("## 🏆 Ranked Candidates")

#     # ---------------- DISPLAY ----------------
#     for result in all_results:

#         st.markdown(f"""
#         <div class="card">
#             <h3>{result['name']} 
#             <span class="score">{result['match_score']:.1f}%</span></h3>

#             <p><b>📄 File:</b> {result['filename']}</p>
#             <p><b>📧 Email:</b> {result['email']}</p>
#             <p><b>🎯 Hobbies:</b> {result['hobbies']}</p>
#         """, unsafe_allow_html=True)

#         # Skills
#         st.markdown('<div class="section-title">🛠 Skills</div>', unsafe_allow_html=True)
#         st.markdown(
#             " ".join([f"<span class='skill'>{s}</span>" for s in result["skills"]]),
#             unsafe_allow_html=True
#         )

#         # Match Strength (Progress Bar)
#         st.markdown('<div class="section-title">📊 Match Strength</div>', unsafe_allow_html=True)
#         st.progress(int(result["match_score"]))

#         # Job Matches
#         st.markdown('<div class="section-title">💼 Top Job Matches</div>', unsafe_allow_html=True)

#         for job in result["matches"][:3]:
#             st.markdown(f"""
#             <div class="card">
#                 <b>{job['title']}</b><br>
#                 Match: {job['score']}%<br>
#                 Skills: {", ".join(job['matched_skills'])}
#             </div>
#             """, unsafe_allow_html=True)

#         # Download summary
#         summary = f"""
# Name: {result['name']}
# Email: {result['email']}
# Skills: {', '.join(result['skills'])}
# Top Job: {result['matches'][0]['title'] if result['matches'] else 'N/A'}
# """

#         st.download_button(
#             "📥 Download Summary",
#             summary,
#             file_name=f"{result['filename']}_summary.txt"
#         )

#         st.markdown("</div>", unsafe_allow_html=True)
#         st.markdown("---")

#     # ---------------- LEARNING SECTION ----------------
#     st.markdown("## 📚 Smart Learning Suggestions")

#     top = all_results[0]

#     skills = [s.lower() for s in top["skills"]]

#     if "python" in skills:
#         st.info("🐍 Improve Python → https://www.youtube.com/watch?v=_uQrJ0TkZlc")

#     if "machine learning" in skills:
#         st.info("🤖 Learn ML → https://www.youtube.com/watch?v=GwIo3gDZCVQ")

#     if "sql" in skills:
#         st.info("🗄️ Master SQL → https://www.youtube.com/watch?v=HXV3zeQKqGY")

#     st.markdown("### 🎯 Career Growth")
#     st.write("""
#     - Resume Building Tips  
#     - Interview Preparation  
#     - Communication Skills  
#     """)