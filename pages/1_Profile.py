
import streamlit as st

from database import operations


st.set_page_config(
    page_title="My Profile - UniSphere",
    page_icon="👤",
    layout="wide"
)




if not st.session_state.get("logged_in", False):
    st.warning("Please log in to view your profile.")
    st.stop()


student_id = st.session_state.student_id

student = operations.get_student_by_id(student_id)

if not student:
    st.error("Student profile not found.")
    st.stop()





st.title("👤 My Student Profile")

st.write(
    "View and update your academic and personal information."
)

st.divider()



with st.form("profile_form"):

    st.subheader("Personal Information")

    name = st.text_input(
        "Full Name",
        value=student.get("name") or ""
    )

    st.subheader("Academic Information")

    programme = st.text_input(
        "Programme",
        value=student.get("programme") or "",
        placeholder="Example: Computer Science and Engineering"
    )

    year_value = student.get("year")

    try:
        year_value = int(year_value) if year_value else 1
    except (ValueError, TypeError):
        year_value = 1

    year = st.selectbox(
        "Year of Study",
        options=[1, 2, 3, 4],
        index=max(0, min(3, year_value - 1)),
        format_func=lambda value: f"Year {value}"
    )

    st.subheader("About Me")

    bio = st.text_area(
        "Write a short introduction",
        value=student.get("bio") or "",
        placeholder="Tell other students about yourself..."
    )

    st.subheader("Skills")

    skills = st.text_input(
        "Your Skills",
        value=student.get("skills") or "",
        placeholder="Python, C, Data Structures, Machine Learning"
    )

    st.caption("Separate multiple skills using commas.")

    submitted = st.form_submit_button(
        "Save Profile",
        use_container_width=True,
        type="primary"
    )



if submitted:

    if not name.strip():
        st.error("Full name cannot be empty.")

    else:

        success = operations.update_profile(
            student_id,
            name.strip(),
            programme.strip(),
            year,
            bio.strip(),
            skills.strip()
        )

        if success:
            st.success("Profile updated successfully! 🎉")
            st.rerun()
        else:
            st.error("Unable to update profile.")



st.divider()

st.subheader("Your Profile Preview")

updated_student = operations.get_student_by_id(student_id)

st.markdown(f"### {updated_student['name']}")

st.write(
    "**Programme:**",
    updated_student.get("programme") or "Not added"
)

st.write(
    "**Year:**",
    updated_student.get("year") or "Not added"
)

st.write("**About Me:**")

st.write(
    updated_student.get("bio") or "No introduction added yet."
)

st.write("**Skills:**")

if updated_student.get("skills"):
    skill_list = [
        skill.strip()
        for skill in updated_student["skills"].split(",")
        if skill.strip()
    ]

    if skill_list:
        st.write(" | ".join(skill_list))
    else:
        st.write("No skills added yet.")
else:
    st.write("No skills added yet.")
