"""Streamlit deployment entrypoint for FutureAI: Campus to Corporate."""

import streamlit as st


st.set_page_config(
    page_title="FutureAI: Campus to Corporate",
    page_icon="FA",
    layout="wide",
)


PAGES = [
    "Home",
    "Courses",
    "Registration",
    "Testimony",
    "Profile",
    "Events",
    "Contact",
]

HERO_IMAGES = {
    "Home": "https://images.unsplash.com/photo-1523240795612-9a054b0db644?auto=format&fit=crop&w=1800&q=80",
    "Courses": "https://images.unsplash.com/photo-1531482615713-2afd69097998?auto=format&fit=crop&w=1800&q=80",
    "Registration": "https://images.unsplash.com/photo-1551836022-d5d88e9218df?auto=format&fit=crop&w=1800&q=80",
    "Testimony": "https://images.unsplash.com/photo-1521737604893-d14cc237f11d?auto=format&fit=crop&w=1800&q=80",
    "Profile": "https://images.unsplash.com/photo-1556761175-b413da4baf72?auto=format&fit=crop&w=1800&q=80",
    "Events": "https://images.unsplash.com/photo-1511578314322-379afb476865?auto=format&fit=crop&w=1800&q=80",
    "Contact": "https://images.unsplash.com/photo-1556761175-5973dc0f32e7?auto=format&fit=crop&w=1800&q=80",
}


def apply_styles() -> None:
    st.markdown(
        """
        <style>
        :root {
            --teal: #0b8f8a;
            --green: #2e8f54;
            --coral: #d95d4c;
            --gold: #d7a928;
            --ink: #172121;
            --muted: #586766;
            --line: #d8e2df;
            --paper: #f7fbfa;
            --mint: #dff3ee;
        }
        .stApp { background: var(--paper); color: var(--ink); }
        [data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid var(--line); }
        .hero {
            min-height: 500px;
            border-radius: 8px;
            padding: 64px 42px;
            display: flex;
            align-items: end;
            color: white;
            background:
                linear-gradient(90deg, rgba(11,35,34,.88), rgba(11,35,34,.48), rgba(11,35,34,.12)),
                var(--hero) center / cover no-repeat;
            margin-bottom: 36px;
        }
        .hero h1 { font-size: clamp(2.4rem, 6vw, 5.4rem); line-height: 1.05; margin: 0; max-width: 900px; }
        .hero p { font-size: 1.15rem; max-width: 760px; }
        .eyebrow { color: var(--gold); font-weight: 900; text-transform: uppercase; letter-spacing: .04em; }
        .section-title { font-size: clamp(2rem, 4vw, 3.2rem); line-height: 1.08; font-weight: 900; margin: 0 0 12px; }
        .card {
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 22px;
            box-shadow: 0 16px 36px rgba(23, 33, 33, 0.08);
            min-height: 170px;
        }
        .metric { color: var(--teal); font-size: 2.7rem; font-weight: 900; line-height: 1; }
        .pill {
            display: inline-block;
            margin: 4px 6px 4px 0;
            padding: 7px 10px;
            border-radius: 8px;
            background: var(--mint);
            color: #086966;
            font-weight: 800;
        }
        .footer {
            margin-top: 40px;
            padding: 28px;
            border-radius: 8px;
            background: #172121;
            color: #d9e8e4;
        }
        div[data-testid="stButton"] > button {
            border-radius: 8px;
            font-weight: 800;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def hero(page: str, title: str, body: str, eyebrow: str) -> None:
    st.markdown(
        f"""
        <section class="hero" style="--hero: url('{HERO_IMAGES[page]}')">
          <div>
            <p class="eyebrow">{eyebrow}</p>
            <h1>{title}</h1>
            <p>{body}</p>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def section_title(eyebrow: str, title: str, body: str = "") -> None:
    st.markdown(f"<p class='eyebrow'>{eyebrow}</p><div class='section-title'>{title}</div>", unsafe_allow_html=True)
    if body:
        st.write(body)


def card(title: str, body: str, tag: str | None = None) -> None:
    tag_html = f"<p class='eyebrow'>{tag}</p>" if tag else ""
    st.markdown(f"<div class='card'>{tag_html}<h3>{title}</h3><p>{body}</p></div>", unsafe_allow_html=True)


def home_page() -> None:
    hero(
        "Home",
        "Move from classroom confidence to corporate readiness.",
        "FutureAI blends practical AI learning, live business cases, profile building, interview practice, and mentor review into one guided campus-to-corporate journey.",
        "AI career accelerator",
    )
    section_title("The outcome", "A complete bridge between learning AI and using AI at work.")
    c1, c2, c3 = st.columns(3)
    with c1:
        card("12 week journey", "Guided project learning, mentor reviews, and employability checkpoints.", "12")
    with c2:
        card("8+ portfolio assets", "Dashboards, notebooks, demos, case presentations, and interview stories.", "8+")
    with c3:
        card("4 participant paths", "Students, mentors, colleges, and corporate partners move through one shared model.", "4")

    st.divider()
    left, right = st.columns([1, 1])
    with left:
        st.image(
            "https://images.unsplash.com/photo-1517048676732-d65bc937f952?auto=format&fit=crop&w=1400&q=80",
            use_container_width=True,
        )
    with right:
        section_title("How it works", "Training, practice, feedback, and career packaging in one rhythm.")
        st.markdown(
            """
            1. Foundation sprint: Python, data handling, AI vocabulary, and diagnostic tests.
            2. Project studios: analytics dashboards, ML experiments, GenAI assistants, and sector demos.
            3. Corporate readiness: resume, LinkedIn, GitHub, mock interviews, and final presentation review.
            """
        )
        st.markdown(
            "<span class='pill'>Live projects</span><span class='pill'>Mentor review</span><span class='pill'>Placement support</span><span class='pill'>College cohorts</span>",
            unsafe_allow_html=True,
        )


def courses_page() -> None:
    hero(
        "Courses",
        "Practical AI tracks with clear deliverables.",
        "Each course is designed around projects, mentor feedback, interview language, and proof-of-work assets that can be shared with recruiters.",
        "Course detail",
    )
    section_title("Catalog", "Choose the right track.")
    selected = st.radio("Filter courses", ["All", "Foundation", "Career", "Advanced"], horizontal=True)
    courses = [
        ("AI and Data Foundations", "Foundation", "Python, SQL, spreadsheet analytics, visualization, and three data stories."),
        ("Machine Learning Studio", "Advanced", "Supervised learning, metrics, tuning, explainability, and an end-to-end ML capstone."),
        ("Generative AI for Business", "Advanced", "Prompt systems, assistants, RAG basics, workflow automation, and responsible AI."),
        ("Corporate Readiness Lab", "Career", "Resume, LinkedIn, GitHub packaging, mock interviews, and final profile review."),
        ("AI Literacy for Every Branch", "Foundation", "AI concepts, branch-specific examples, responsible AI, and non-coding use cases."),
        ("Industry Project Sprint", "Career", "Problem framing, team execution, mentor review, and demo day evaluation."),
    ]
    visible = [item for item in courses if selected == "All" or item[1] == selected]
    for row in range(0, len(visible), 3):
        cols = st.columns(3)
        for col, item in zip(cols, visible[row : row + 3]):
            with col:
                card(item[0], item[2], item[1])


def registration_page() -> None:
    hero(
        "Registration",
        "Start with a short readiness conversation.",
        "Tell us your current stage, preferred course, and career goal. The admissions team can map the right learning path.",
        "Registration",
    )
    section_title("Apply", "FutureAI cohort interest form.")
    with st.form("registration"):
        c1, c2 = st.columns(2)
        name = c1.text_input("Full name")
        email = c2.text_input("Email")
        phone = c1.text_input("Mobile number")
        institution = c2.text_input("College or company")
        stage = c1.selectbox("Current stage", ["Select one", "First or second year student", "Final year student", "Recent graduate", "Working professional", "College representative"])
        track = c2.selectbox("Preferred track", ["Select track", "AI and Data Foundations", "Machine Learning Studio", "Generative AI for Business", "Corporate Readiness Lab", "College cohort partnership"])
        goal = st.text_area("Career goal")
        submitted = st.form_submit_button("Submit registration interest")
    if submitted:
        if name and email and phone and institution and stage != "Select one" and track != "Select track":
            st.success("Thanks. Your FutureAI inquiry is ready for the admissions team.")
        else:
            st.warning("Please complete the required fields before submitting.")


def testimony_page() -> None:
    hero(
        "Testimony",
        "Confidence grows when practice becomes visible.",
        "Sample stories show the outcomes the program is designed to create: clearer thinking, stronger portfolios, and better placement conversations.",
        "Voices from the journey",
    )
    section_title("Testimony", "Student, faculty, and hiring partner perspectives.")
    testimonials = [
        ("Ananya R.", "Final year student", "Before FutureAI, I knew Python syntax but could not explain a project. The capstone review helped me talk about problem, data, model, and business impact."),
        ("Dr. Menon", "Placement coordinator", "The structure works well for campus delivery. We could track attendance, project progress, mentor comments, and final readiness."),
        ("Rahul S.", "Analytics hiring lead", "The candidates had portfolio links and could discuss tradeoffs. That made screening much more useful than a certificate-only profile."),
    ]
    cols = st.columns(3)
    for col, (name, role, quote) in zip(cols, testimonials):
        with col:
            card(name, f"{quote}<br><br><strong>{role}</strong>")


def profile_page() -> None:
    hero(
        "Profile",
        "Package skills into a career-ready identity.",
        "FutureAI helps learners turn classroom learning into resume bullets, GitHub projects, LinkedIn proof, and confident interview stories.",
        "Profile builder",
    )
    section_title("Role paths", "Dynamic profile plans for every participant.")
    tabs = st.tabs(["Student", "Mentor", "College", "Corporate"])
    with tabs[0]:
        card("Portfolio assets", "Three data stories, one ML experiment, one GenAI workflow, and one capstone demo link.")
        card("Career packaging", "Resume headline, LinkedIn summary, GitHub readme, interview pitch, and project explainer.")
    with tabs[1]:
        card("Review system", "Rubrics for project quality, reasoning, communication, and professional readiness.")
        card("Mentor visibility", "Session plans, feedback notes, demo day participation, and learner transformation stories.")
    with tabs[2]:
        card("Cohort dashboard", "Attendance, skill growth, assignment completion, project status, and final readiness summary.")
        card("Campus brand", "AI club activity, bootcamp reports, demo day photos, and employability outcome snapshots.")
    with tabs[3]:
        card("Hiring signal", "Candidates with visible work, project explanations, communication practice, and business context.")
        card("Partner value", "Guest talks, challenge statements, internship funnels, and early talent discovery.")


def events_page() -> None:
    hero(
        "Events",
        "Workshops, demo days, and career readiness sprints.",
        "Use events to create momentum on campus: launch talks, skill bootcamps, hackathons, project reviews, and corporate interactions.",
        "Campus events",
    )
    section_title("Program calendar", "Sample event formats.")
    events = [
        ("Week 1", "AI Career Orientation", "Program roadmap, skill diagnostic, profile goals, and project examples."),
        ("Week 3", "Data Storytelling Workshop", "Students turn raw data into a clear dashboard and business recommendation."),
        ("Week 7", "GenAI Workflow Challenge", "Teams design responsible AI assistants for education, HR, finance, or customer support."),
        ("Week 12", "Campus to Corporate Demo Day", "Final project presentations, mentor scoring, recruiter conversations, and awards."),
    ]
    for date, title, body in events:
        card(title, body, date)


def contact_page() -> None:
    hero(
        "Contact",
        "Bring FutureAI to your campus or career plan.",
        "Talk to the admissions and partnerships team about student cohorts, college programs, custom workshops, or corporate hiring collaborations.",
        "Contact",
    )
    section_title("Reach us", "Tell us what you want to build.")
    with st.form("contact"):
        c1, c2 = st.columns(2)
        c1.text_input("Name")
        c2.text_input("Email")
        c1.selectbox("Inquiry type", ["Student admission", "College partnership", "Corporate hiring", "Workshop request"])
        c2.text_input("City")
        st.text_area("Message")
        submitted = st.form_submit_button("Send message")
    if submitted:
        st.success("Thanks. Your message is ready for the FutureAI team.")
    card("Admissions desk", "hello@futureai-campus.example<br>Replace this with your real email, phone, and WhatsApp link.")


def main() -> None:
    apply_styles()
    st.sidebar.markdown("## FutureAI")
    st.sidebar.caption("Campus to Corporate")
    page = st.sidebar.radio("Website pages", PAGES)
    st.sidebar.divider()
    st.sidebar.write("Deploy this file on Streamlit Community Cloud:")
    st.sidebar.code("streamlit_app.py")

    pages = {
        "Home": home_page,
        "Courses": courses_page,
        "Registration": registration_page,
        "Testimony": testimony_page,
        "Profile": profile_page,
        "Events": events_page,
        "Contact": contact_page,
    }
    pages[page]()
    st.markdown("<div class='footer'>FutureAI: Campus to Corporate | AI learning, project practice, and career readiness.</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
