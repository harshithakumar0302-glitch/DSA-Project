
from collections import deque


class Graph:

    def __init__(self):

        self.adjacency_list = {}


    def add_vertex(self, student):
        if student not in self.adjacency_list:
            self.adjacency_list[student] = set()


    def add_edge(self, student1, student2):

        if student1 == student2:
            return False

        self.add_vertex(student1)
        self.add_vertex(student2)

        self.adjacency_list[student1].add(student2)
        self.adjacency_list[student2].add(student1)

        return True


    def remove_edge(self, student1, student2):

        if student1 in self.adjacency_list:
            self.adjacency_list[student1].discard(student2)

        if student2 in self.adjacency_list:
            self.adjacency_list[student2].discard(student1)


    def get_neighbors(self, student):

        return self.adjacency_list.get(student, set()).copy()


    def mutual_connections(self, student1, student2):

        connections1 = self.get_neighbors(student1)
        connections2 = self.get_neighbors(student2)

        return connections1.intersection(connections2)


    def shortest_path(self, start, end):

        if start not in self.adjacency_list:
            return None

        if end not in self.adjacency_list:
            return None

        if start == end:
            return [start]


        queue = deque([[start]])

       
        visited = {start}

        while queue:

            path = queue.popleft()
            current = path[-1]

            for neighbor in self.adjacency_list[current]:

                if neighbor not in visited:

                    new_path = path + [neighbor]

                    if neighbor == end:
                        return new_path

                    visited.add(neighbor)
                    queue.append(new_path)

        
        return None

    
    def connection_degrees(self, student):

        if student not in self.adjacency_list:
            return {1: set(), 2: set(), 3: set()}

        degrees = {
            1: set(),
            2: set(),
            3: set()
        }

        
        queue = deque([(student, 0)])
        visited = {student}

        while queue:

            current, distance = queue.popleft()

            if distance == 3:
                continue

            for neighbor in self.adjacency_list[current]:

                if neighbor not in visited:

                    visited.add(neighbor)
                    new_distance = distance + 1

                    degrees[new_distance].add(neighbor)

                    queue.append((neighbor, new_distance))

        return degrees

    
    def get_degree(self, student1, student2):

        path = self.shortest_path(student1, student2)

        if path is None:
            return -1

        return len(path) - 1

    
    def display_graph(self):

        for student, connections in self.adjacency_list.items():
            print(student, "->", sorted(connections))



if __name__ == "__main__":

    graph = Graph()

   
    graph.add_edge("Tarika", "Rahul")
    graph.add_edge("Tarika", "Priya")
    graph.add_edge("Rahul", "Arjun")
    graph.add_edge("Priya", "Sneha")
    graph.add_edge("Arjun", "Sneha")

    print("\nUniSphere STUDENT NETWORK")

    graph.display_graph()

    print("\nDirect connections of Tarika:")
    print(graph.get_neighbors("Tarika"))

    print("\nMutual connections:")
    print(graph.mutual_connections("Rahul", "Priya"))

    print("\nShortest path:")
    print(graph.shortest_path("Tarika", "Sneha"))

    print("\nConnection degrees:")
    print(graph.connection_degrees("Tarika"))

    print("\nDegree between Tarika and Sneha:")
    print(graph.get_degree("Tarika", "Sneha"))
