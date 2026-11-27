
import heapq
from datetime import datetime


class NewsFeed:

    def __init__(self, graph):
        self.graph = graph

    # Convert creation time into a timestamp
    def _get_timestamp(self, created_at):

        if isinstance(created_at, datetime):
            return created_at.timestamp()

        if isinstance(created_at, (int, float)):
            return float(created_at)

        if isinstance(created_at, str):
            try:
                return datetime.fromisoformat(
                    created_at.replace("Z", "+00:00")
                ).timestamp()
            except ValueError:
                return 0

        return 0


    def generate_feed(self, student, posts, limit=20):

        if limit <= 0:
            return []


        connections = self.graph.get_neighbors(student)


        posts_by_author = {}

        for post in posts:

            author = post.get("author_id")


            if author not in connections:
                continue

            posts_by_author.setdefault(author, []).append(post)


        for author in posts_by_author:

            posts_by_author[author].sort(
                key=lambda post: (
                    self._get_timestamp(post.get("created_at")),
                    int(post.get("id", 0))
                ),
                reverse=True
            )


        priority_queue = []

        for author, author_posts in posts_by_author.items():

            if author_posts:

                post = author_posts[0]

                timestamp = self._get_timestamp(
                    post.get("created_at")
                )

                heapq.heappush(
                    priority_queue,
                    (
                        -timestamp,
                        -int(post.get("id", 0)),
                        str(author),
                        0,
                        author
                    )
                )

        feed = []


        while priority_queue and len(feed) < limit:

            _, _, _, index, author = heapq.heappop(
                priority_queue
            )

            post = posts_by_author[author][index]

            feed.append(post)


            next_index = index + 1

            if next_index < len(posts_by_author[author]):

                next_post = posts_by_author[author][next_index]

                timestamp = self._get_timestamp(
                    next_post.get("created_at")
                )

                heapq.heappush(
                    priority_queue,
                    (
                        -timestamp,
                        -int(next_post.get("id", 0)),
                        str(author),
                        next_index,
                        author
                    )
                )

        return feed

    # Display home feed
    def display_feed(self, student, posts, limit=20):

        feed = self.generate_feed(student, posts, limit)

        print("\nUniSphere HOME FEED")
        print("-----------------------")

        if not feed:
            print("No posts from your connections.")
            return

        for post in feed:

            print("\nAuthor:", post.get("author_name", post.get("author_id")))
            print("Content:", post.get("content"))
            print("Created at:", post.get("created_at"))




if __name__ == "__main__":

    from graph import Graph

    graph = Graph()

    graph.add_edge("Tarika", "Rahul")
    graph.add_edge("Tarika", "Priya")

    graph.add_edge("Rahul", "Arjun")


    posts = [
        {
            "id": 1,
            "author_id": "Rahul",
            "content": "Learning Python!",
            "created_at": "2026-11-20T10:00:00"
        },
        {
            "id": 2,
            "author_id": "Priya",
            "content": "Completed my project!",
            "created_at": "2026-11-22T12:00:00"
        },
        {
            "id": 3,
            "author_id": "Rahul",
            "content": "Studying Data Structures!",
            "created_at": "2026-11-23T10:00:00"
        },
        {
            "id": 4,
            "author_id": "Arjun",
            "content": "My new project!",
            "created_at": "2026-11-23T11:00:00"
        }
    ]

    news_feed = NewsFeed(graph)

    news_feed.display_feed("Tarika", posts)

    print("\nTOP 2 POSTS")

    top_posts = news_feed.generate_feed(
        "Tarika", posts, limit=2
    )

    for post in top_posts:
        print(post["author_id"], "-", post["content"])

