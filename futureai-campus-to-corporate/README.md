# FutureAI: Campus to Corporate Website

This is a standalone static website for the FutureAI: Campus to Corporate program.

## Open

Open `index.html` in a browser:

```text
futureai-campus-to-corporate/index.html
```

## Pages

- Home: program positioning, outcomes, workflow, and featured tracks
- Courses: filterable course detail catalog
- Registration: cohort interest form
- Testimony: sample student, faculty, and hiring partner stories
- Profile: student, mentor, college, and corporate profile paths
- Events: sample campus program calendar
- Contact: inquiry form and admissions details

## Notes

The forms are front-end demos. Connect them to Google Forms, email, a CRM, or a backend endpoint when ready.

## Streamlit Deployment

Use this Streamlit entrypoint:

```text
streamlit_app.py
```

Run locally:

```text
streamlit run futureai-campus-to-corporate/streamlit_app.py
```

On Streamlit Community Cloud, select `streamlit_app.py` as the app entrypoint if the website folder is your GitHub repository root.

The website folder includes its own lightweight `requirements.txt` with Streamlit only.
