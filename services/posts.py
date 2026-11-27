
from database import operations
from core.feed import NewsFeed
from services.connections import build_graph



def create_student_post(student_id, content):

    content = content.strip()

    if not content:
        return False

    return operations.create_post(
        student_id,
        content
    )




def get_all_student_posts():

    return operations.get_all_posts(limit=1000)




def get_student_posts(student_id):

    return operations.get_posts_by_student(
        student_id
    )




def delete_student_post(post_id, student_id):

    return operations.delete_post(
        post_id,
        student_id
    )



def get_news_feed(student_id, limit=20):

    # Load the latest student network
    graph = build_graph()

    # Retrieve posts from the database
    posts = get_all_student_posts()

    # Create the news feed system
    news_feed = NewsFeed(graph)

    # Generate posts according to priority
    return news_feed.generate_feed(
        student_id,
        posts,
        limit
    )




def display_news_feed(student_id, limit=20):

    feed = get_news_feed(student_id, limit)

    print("\nUNISPHERE NEWS FEED")
    print("-----------------------")

    if not feed:
        print("No posts available.")
        return

    for post in feed:

        print("\nPost ID:", post["id"])
        print("Author:", post.get("author_name", post["author_id"]))
        print("Content:", post["content"])
        print("Created at:", post["created_at"])


if __name__ == "__main__":

    print("UNISPHERE POST MANAGEMENT")

    print("\nPost management module loaded successfully!")

    
    posts = get_all_student_posts()

    print("\nTotal posts:", len(posts))
