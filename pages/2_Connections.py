
import streamlit as st

from database import operations
from services import connections



st.set_page_config(
    page_title="Connections - CampusConnect",
    page_icon="🤝",
    layout="wide"
)


if not st.session_state.get("logged_in", False):
    st.warning("Please log in to view your connections.")
    st.stop()


student_id = st.session_state.student_id

st.title("🤝 My Connections")
st.write("Build and manage your campus network.")

st.divider()

all_students = operations.get_all_students()

other_students = [
    student for student in all_students
    if student["id"] != student_id
]

student_lookup = {
    student["id"]: student
    for student in other_students
}

my_connections = connections.get_student_connections(
    student_id
)

connected_ids = {
    student["id"] for student in my_connections
}



st.subheader("Find Students and Connect")

available_students = [
    student for student in other_students
    if student["id"] not in connected_ids
]

if not available_students:

    st.info("No other students are currently available to connect.")

else:

    selected_student_id = st.selectbox(
        "Select a student",
        options=[
            student["id"] for student in available_students
        ],
        format_func=lambda student_id: (
            f"{student_lookup[student_id]['name']} "
            f"(@{student_lookup[student_id]['username']})"
        ),
        key="connection_student_select"
    )

    if st.button(
        "Send Connection Request",
        type="primary",
        key="send_connection_request"
    ):

        success = connections.send_request(
            student_id,
            selected_student_id
        )

        if success:
            st.success("Connection request sent!")
            st.rerun()
        else:
            st.warning(
                "Request could not be sent. It may already be pending."
            )


st.divider()



st.subheader("📩 Received Requests")

received_requests = connections.get_received_requests(
    student_id
)

if not received_requests:

    st.info("You have no pending connection requests.")

else:

    for request in received_requests:

        with st.container(border=True):

            st.write(
                f"**{request['name']}** "
                f"(@{request['username']})"
            )

            st.caption(
                f"Programme: {request.get('programme') or 'Not added'}"
            )

            accept_col, reject_col = st.columns(2)

            with accept_col:

                if st.button(
                    "Accept",
                    key=f"accept_{request['request_id']}",
                    use_container_width=True
                ):

                    updated_graph = connections.accept_request(
                        request["request_id"],
                        student_id
                    )

                    if updated_graph is not None:
                        st.success("Connection accepted!")
                        st.rerun()
                    else:
                        st.error("Unable to accept this request.")

            with reject_col:

                if st.button(
                    "Reject",
                    key=f"reject_{request['request_id']}",
                    use_container_width=True
                ):

                    success = connections.reject_request(
                        request["request_id"],
                        student_id
                    )

                    if success:
                        st.success("Request rejected.")
                        st.rerun()
                    else:
                        st.error("Unable to reject this request.")


st.divider()


st.subheader("📤 Sent Requests")

sent_requests = connections.get_sent_requests(
    student_id
)

if not sent_requests:

    st.info("You have not sent any pending requests.")

else:

    for request in sent_requests:

        with st.container(border=True):

            st.write(
                f"**{request['name']}** "
                f"(@{request['username']})"
            )

            st.caption("Status: Pending")

            if st.button(
                "Cancel Request",
                key=f"cancel_{request['request_id']}"
            ):

                success = connections.cancel_request(
                    request["request_id"],
                    student_id
                )

                if success:
                    st.success("Connection request cancelled.")
                    st.rerun()
                else:
                    st.error("Unable to cancel the request.")


st.divider()


st.subheader("👥 My Accepted Connections")

my_connections = connections.get_student_connections(
    student_id
)

st.metric(
    "Total Connections",
    len(my_connections)
)

if not my_connections:

    st.info("You have not connected with anyone yet.")

else:

    for student in my_connections:

        with st.container(border=True):

            st.write(f"**{student['name']}**")

            st.write(
                f"Username: @{student['username']}"
            )

            st.write(
                f"Programme: {student.get('programme') or 'Not added'}"
            )

            st.write(
                f"Year: {student.get('year') or 'Not added'}"
            )

            if st.button(
                "Remove Connection",
                key=f"remove_{student['id']}"
            ):

                updated_graph = connections.remove_connection(
                    student_id,
                    student["id"]
                )

                if updated_graph is not None:
                    st.success("Connection removed.")
                    st.rerun()
                else:
                    st.error("Unable to remove this connection.")


st.divider()


st.subheader("🔗 Find Mutual Connections")

if not other_students:

    st.info("No other students are registered yet.")

else:

    selected_other_id = st.selectbox(
        "Choose a student to compare your network with",
        options=[
            student["id"] for student in other_students
        ],
        format_func=lambda other_id: (
            f"{student_lookup[other_id]['name']} "
            f"(@{student_lookup[other_id]['username']})"
        ),
        key="mutual_student_select"
    )

    if st.button(
        "Find Mutual Connections",
        key="find_mutual_connections"
    ):

        mutual_ids = connections.get_mutual_connections(
            student_id,
            selected_other_id
        )

        other_name = student_lookup[selected_other_id]["name"]

        if mutual_ids:

            st.success(
                f"You and {other_name} share "
                f"{len(mutual_ids)} mutual connection(s)."
            )

            for mutual_id in mutual_ids:

                mutual_student = operations.get_student_by_id(
                    mutual_id
                )

                if mutual_student:
                    st.write(
                        f"- {mutual_student['name']} "
                        f"(@{mutual_student['username']})"
                    )

        else:

            st.info(
                f"You and {other_name} do not have any mutual connections."
            )
