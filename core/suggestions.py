
import heapq


class StudentSuggestions:

    def __init__(self, graph):
        self.graph = graph

    
    def get_candidates(self, student):

        adjacency = self.graph.adjacency_list

        
        if student not in adjacency:
            return {}

        
        direct_connections = adjacency[student]

        
        candidate_scores = {}

        
        for friend in direct_connections:

            
            for candidate in adjacency[friend]:

                
                if candidate == student:
                    continue

                
                if candidate in direct_connections:
                    continue

                
                candidate_scores[candidate] = (
                    candidate_scores.get(candidate, 0) + 1
                )

        return candidate_scores

    
    def recommend_students(self, student, limit=10):

        if limit <= 0:
            return []

        candidate_scores = self.get_candidates(student)

        
        heap = []

       
        for index, (candidate, score) in enumerate(
            candidate_scores.items()
        ):

            
            heapq.heappush(
                heap,
                (
                    -score,
                    str(candidate),
                    index,
                    candidate
                )
            )

        recommendations = []

       
        while heap and len(recommendations) < limit:

            negative_score, _, _, candidate = heapq.heappop(heap)

            score = -negative_score

            mutual = (
                self.graph.get_neighbors(candidate)
                & self.graph.get_neighbors(student)
            )

            recommendations.append({
                "student_id": candidate,
                "mutual_count": score,
                "mutual_connections": sorted(mutual, key=str)
            })

        return recommendations
 
    def display_recommendations(self, student, limit=10):

        recommendations = self.recommend_students(
            student, limit
        )

        print("\nPEOPLE YOU MAY KNOW")
        print("-------------------")

        if not recommendations:
            print("No recommendations available.")
            return

        for recommendation in recommendations:

            print("\nStudent:", recommendation["student_id"])

            print(
                "Mutual connections:",
                recommendation["mutual_count"]
            )

            print(
                "Connected through:",
                recommendation["mutual_connections"]
            )




if __name__ == "__main__":

    from graph import Graph

    graph = Graph()

    
    graph.add_edge("Tarika", "Rahul")
    graph.add_edge("Tarika", "Priya")

    graph.add_edge("Rahul", "Arjun")
    graph.add_edge("Priya", "Arjun")

    graph.add_edge("Rahul", "Sneha")
    graph.add_edge("Priya", "Sneha")

    graph.add_edge("Rahul", "Karan")

   
    suggestions = StudentSuggestions(graph)

   
    suggestions.display_recommendations("Tarika")

    
    print("\nTOP 2 RECOMMENDATIONS")

    print(
        suggestions.recommend_students("Tarika", limit=2)
    )
