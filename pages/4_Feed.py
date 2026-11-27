
import streamlit as st

from services.posts import (
    create_student_post,
    get_news_feed,
    get_student_posts,
    delete_student_post
)



st.set_page_config(
    page_title="UniSphere- Home Feed",
    page_icon="📰",
    layout="wide"
)




if not st.session_state.get("logged_in", False):

    st.warning("Please log in to access the home feed.")
    st.stop()


student_id = st.session_state.student_id




st.title("📰 UniSphere Home Feed")

st.write(
    "Share your thoughts, projects and achievements "
    "with your campus connections."
)

st.divider()



st.subheader("✍️ Create a New Post")

with st.form("create_post_form", clear_on_submit=True):

    post_content = st.text_area(
        "What's on your mind?",
        placeholder=(
            "Share your project, technical ideas, "
            "achievements or updates..."
        ),
        max_chars=2000
    )

    publish_button = st.form_submit_button(
        "Publish Post",
        type="primary",
        use_container_width=True
    )

    if publish_button:

        if not post_content.strip():

            st.error("Post content cannot be empty.")

        else:

            success = create_student_post(
                student_id,
                post_content
            )

            if success:

                st.success("Your post has been published successfully!")

                st.rerun()

            else:

                st.error("Unable to publish your post.")


st.divider()




st.subheader("📝 My Posts")

my_posts = get_student_posts(student_id)

if not my_posts:

    st.info("You have not created any posts yet.")

else:

    for post in my_posts:

        with st.container(border=True):

            st.markdown("### 👤 Your Post")

            st.write(post.get("content", ""))

            st.caption(
                f"Posted on: {post.get('created_at', 'Date unavailable')}"
            )

            if st.button(
                "🗑️ Delete Post",
                key=f"delete_my_post_{post['id']}"
            ):

                success = delete_student_post(
                    post["id"],
                    student_id
                )

                if success:

                    st.success("Your post has been deleted.")

                    st.rerun()

                else:

                    st.error("Unable to delete this post.")


st.divider()




st.subheader("🏠 Posts From Your Connections")

feed = get_news_feed(
    student_id,
    limit=50
)


if not feed:

    st.info(
        "Your home feed is empty. "
        "Connect with other students to see their posts here."
    )

else:

    for post in feed:

        with st.container(border=True):

            author_name = post.get(
                "author_name",
                f"Student {post.get('author_id')}"
            )

            st.markdown(
                f"### 👤 {author_name}"
            )

            st.caption(
                f"Posted on: {post.get('created_at', 'Date unavailable')}"
            )

            st.write(
                post.get("content", "")
            )


st.divider()




st.subheader("About Your News Feed")

st.write(
    """
    - Posts from your accepted connections are displayed.
    - Newer posts appear before older posts.
    - Your own posts are available separately under My Posts.
    - You can delete only your own posts.
    - The feed uses a heap-based priority queue to merge
      posts in newest-first order.
    """
)

st.caption("UniSphere | Student Networking Platform")

