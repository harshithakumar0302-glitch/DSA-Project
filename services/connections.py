
from database import operations
from core.graph import Graph



def build_graph():

    graph = Graph()

    students = operations.get_all_students()

    for student in students:
        graph.add_vertex(student["id"])


    for student in students:

        student_id = student["id"]

        connected_students = operations.get_connection_ids(
            student_id
        )

        for connected_id in connected_students:


            if student_id < connected_id:
                graph.add_edge(student_id, connected_id)

    return graph



def send_request(sender_id, receiver_id):

    if sender_id == receiver_id:
        return False

    return operations.send_connection_request(
        sender_id,
        receiver_id
    )



def accept_request(request_id, receiver_id):

    success = operations.accept_connection_request(
        request_id,
        receiver_id
    )

    if success:
        return build_graph()

    return None



def reject_request(request_id, receiver_id):

    return operations.reject_connection_request(
        request_id,
        receiver_id
    )



def cancel_request(request_id, sender_id):

    return operations.cancel_connection_request(
        request_id,
        sender_id
    )


def remove_connection(student_id, other_student_id):

    success = operations.remove_connection(
        student_id,
        other_student_id
    )

    if success:
        return build_graph()

    return None



def get_student_connections(student_id):

    return operations.get_connections(student_id)



def get_received_requests(student_id):

    return operations.get_pending_requests(student_id)


def get_sent_requests(student_id):

    return operations.get_sent_requests(student_id)



def get_mutual_connections(student1_id, student2_id):

    graph = build_graph()

    mutual = graph.mutual_connections(
        student1_id,
        student2_id
    )

    return sorted(mutual)




def get_shortest_connection_path(student1_id, student2_id):

    graph = build_graph()

    return graph.shortest_path(
        student1_id,
        student2_id
    )



def get_connection_degrees(student_id):

    graph = build_graph()

    return graph.connection_degrees(student_id)



def get_degree_between_students(student1_id, student2_id):

    graph = build_graph()

    return graph.get_degree(
        student1_id,
        student2_id
    )




def display_student_network():

    graph = build_graph()

    print("\nUNISPHERE STUDENT NETWORK")
    print("-----------------------------")

    graph.display_graph()



if __name__ == "__main__":

    print("UNISPHERE CONNECTION MANAGEMENT")

    # Load graph from SQLite database
    graph = build_graph()

    print("\nStudent network:")
    graph.display_graph()

    print("\nConnection management module loaded successfully!")
