
import streamlit as st

from services.auth import register_user, login_user
from database.operations import get_student_by_id



st.set_page_config(
    page_title="UniSphere",
    page_icon="🎓",
    layout="wide"
)




if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "student_id" not in st.session_state:
    st.session_state.student_id = None




def show_header():

    st.title("🎓 UniSphere")

    st.caption(
        "Connect with students, share ideas and build your campus network."
    )

    st.divider()




def registration_page():

    st.subheader("Create Your Account")

    with st.form("registration_form"):

        name = st.text_input("Full Name")

        username = st.text_input("Choose Username")

        password = st.text_input(
            "Create Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Register",
            use_container_width=True
        )

        if submitted:

            if not name.strip() or not username.strip():
                st.error("Please fill in all required fields.")

            elif password != confirm_password:
                st.error("Passwords do not match.")

            else:

                success, result = register_user(
                    username,
                    password,
                    name
                )

                if success:
                    st.success(
                        "Registration successful! Please log in."
                    )
                else:
                    st.error(result)




def login_page():

    st.subheader("Welcome Back!")

    with st.form("login_form"):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Login",
            use_container_width=True
        )

        if submitted:

            student = login_user(username, password)

            if student:

                st.session_state.logged_in = True
                st.session_state.student_id = student["id"]

                st.success("Login successful!")

                st.rerun()

            else:
                st.error("Invalid username or password.")




def dashboard_page():

    student = get_student_by_id(
        st.session_state.student_id
    )

    if not student:

        st.error("Student account could not be found.")

        st.session_state.logged_in = False
        st.session_state.student_id = None

        st.rerun()
        return

    st.title(
        f"Welcome, {student['name']}! 👋"
    )

    st.write(
        "Welcome to your UniSphere student dashboard."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Your Account")
        st.write("**Name:**", student["name"])
        st.write("**Username:**", student["username"])

    with col2:
        st.subheader("Your Academic Details")
        st.write(
            "**Programme:**",
            student["programme"] or "Not added yet"
        )
        st.write(
            "**Year:**",
            student["year"] or "Not added yet"
        )

    st.divider()

    st.subheader("UniSphere Features")

    st.info(
        "Profile management, connections, student search "
        "and the home feed will be added in the next steps."
    )

    if st.button("Logout", type="primary"):

        st.session_state.logged_in = False
        st.session_state.student_id = None

        st.rerun()




def main():

    show_header()

    if st.session_state.logged_in:

        dashboard_page()

    else:

        login_tab, register_tab = st.tabs(
            ["Login", "Register"]
        )

        with login_tab:
            login_page()

        with register_tab:
            registration_page()


if __name__ == "__main__":
    main()
