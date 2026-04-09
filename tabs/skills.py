import streamlit as st

def render_skills_tab(SKILLS, PROFILE_FACTS, language, translations):
    st.subheader(translations["skill_map"])

    for group, items in SKILLS.items():
        skills_text = ", ".join(items)
        st.markdown(
            f"""
            <div class='panel'>
                <strong>{group}</strong>
                <div style='margin-top:0.45rem'>
                    {skills_text}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.subheader(translations["strengths"])

    for s in PROFILE_FACTS["strengths"]:
        st.markdown(f"- {s}")