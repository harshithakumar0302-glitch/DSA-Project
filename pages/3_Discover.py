
import streamlit as st

from database import operations
from core.trie import Trie
from core.graph import Graph
from core.suggestions import StudentSuggestions
from services.connections import build_graph


st.set_page_config(
    page_title="Discover - UniSphere",
    page_icon="🔎",
    layout="wide"
)



if not st.session_state.get("logged_in", False):
    st.warning("Please log in to discover students.")
    st.stop()


student_id = st.session_state.student_id

st.title("🔎 Discover Students")
st.write("Find students and expand your campus network.")

st.divider()



all_students = operations.get_all_students()

other_students = [
    student for student in all_students
    if student["id"] != student_id
]

student_lookup = {
    student["id"]: student
    for student in all_students
}




student_trie = Trie()

for student in all_students:

    # Insert student name
    student_trie.insert(
        student.get("name", ""),
        student["id"]
    )

    # Insert username
    student_trie.insert(
        student.get("username", ""),
        student["id"]
    )


st.subheader("Search Students")

search_text = st.text_input(
    "Search by name or username",
    placeholder="Start typing a name or username..."
)

if search_text.strip():

    search_results = student_trie.search(
        search_text,
        limit=20
    )

    # Remove duplicate students
    matched_ids = list(dict.fromkeys(
        student_id_value
        for word, student_id_value in search_results
    ))

    if matched_ids:

        st.write("Search suggestions:")

        for matched_id in matched_ids:

            student = student_lookup.get(matched_id)

            if student:

                with st.container(border=True):

                    st.write(f"**{student['name']}**")

                    st.caption(
                        f"Username: @{student['username']}"
                    )

                    st.write(
                        "Programme:",
                        student.get("programme") or "Not added"
                    )

                    st.write(
                        "Year:",
                        student.get("year") or "Not added"
                    )

    else:

        st.info("No students found for this search.")


st.divider()



st.subheader("👥 People You May Know")

graph = build_graph()

suggestion_engine = StudentSuggestions(graph)

recommendations = suggestion_engine.recommend_students(
    student_id,
    limit=10
)

if recommendations:

    for recommendation in recommendations:

        recommended_id = recommendation["student_id"]

        student = student_lookup.get(recommended_id)

        if student:

            with st.container(border=True):

                st.write(f"**{student['name']}**")

                st.caption(
                    f"Username: @{student['username']}"
                )

                st.write(
                    "Programme:",
                    student.get("programme") or "Not added"
                )

                st.write(
                    "Mutual connections:",
                    recommendation["mutual_count"]
                )

                mutual_names = []

                for mutual_id in recommendation["mutual_connections"]:

                    mutual_student = student_lookup.get(mutual_id)

                    if mutual_student:
                        mutual_names.append(
                            mutual_student["name"]
                        )

                if mutual_names:

                    st.write(
                        "Connected through:",
                        ", ".join(mutual_names)
                    )

else:

    st.info(
        "No recommendations available yet. "
        "Connect with more students to receive suggestions."
    )


st.divider()



st.subheader("🔗 Connection Degree and Shortest Path")

if other_students:

    selected_id = st.selectbox(
        "Select a student",
        options=[
            student["id"] for student in other_students
        ],
        format_func=lambda selected: (
            f"{student_lookup[selected]['name']} "
            f"(@{student_lookup[selected]['username']})"
        ),
        key="discover_path_student"
    )

    if st.button(
        "Find Connection Path",
        type="primary"
    ):

        degree = graph.get_degree(
            student_id,
            selected_id
        )

        path = graph.shortest_path(
            student_id,
            selected_id
        )

        if degree == -1:

            st.warning(
                "There is no connection path between these students."
            )

        else:

            if degree == 1:
                st.success("First-degree connection.")
            elif degree == 2:
                st.success("Second-degree connection.")
            elif degree == 3:
                st.success("Third-degree connection.")
            else:
                st.info(
                    f"Connection degree: {degree}"
                )

            path_names = []

            for path_id in path:

                path_student = student_lookup.get(path_id)

                if path_student:
                    path_names.append(path_student["name"])
                else:
                    path_names.append(str(path_id))

            st.write("**Shortest connection chain:**")

            st.info(" → ".join(path_names))

            st.write(
                f"Number of connections in the path: {degree}"
            )

else:

    st.info("No other registered students to compare with.")
