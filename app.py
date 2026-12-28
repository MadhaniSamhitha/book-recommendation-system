import streamlit as st
import pandas as pd

st.set_page_config(page_title="Book Recommendation System", page_icon="📚")

books = pd.DataFrame([
    ["The Silent Patient", "Alex Michaelides", "Thriller", 4.5],
    ["Gone Girl", "Gillian Flynn", "Thriller", 4.7],
    ["Harry Potter", "J.K. Rowling", "Fantasy", 4.9],
    ["The Hobbit", "J.R.R. Tolkien", "Fantasy", 4.8],
    ["The Alchemist", "Paulo Coelho", "Fiction", 4.6],
    ["Atomic Habits", "James Clear", "Self-Help", 4.9],
    ["Rich Dad Poor Dad", "Robert Kiyosaki", "Finance", 4.5],
    ["The Psychology of Money", "Morgan Housel", "Finance", 4.8],
    ["It Ends With Us", "Colleen Hoover", "Romance", 4.4],
    ["Pride and Prejudice", "Jane Austen", "Romance", 4.7]
], columns=["Title", "Author", "Genre", "Rating"])

st.title("📚 Book Recommendation System")
st.write("Find books based on your favourite genre!")

genre = st.selectbox(
    "Choose your favourite genre",
    sorted(books["Genre"].unique())
)

rating = st.slider("Minimum rating", 1.0, 5.0, 4.0)

st.subheader("✨ Recommended Books")

result = books[
    (books["Genre"] == genre) &
    (books["Rating"] >= rating)
].sort_values("Rating", ascending=False)

if len(result) > 0:
    st.dataframe(result, use_container_width=True)
else:
    st.info("No matching books found.")

st.subheader("🔥 Popular Books")

st.dataframe(
    books.sort_values("Rating", ascending=False).head(5),
    use_container_width=True
)

st.subheader("🔍 Search Books")

search = st.text_input("Enter book title or author")

if search:
    filtered = books[
        books["Title"].str.contains(search, case=False) |
        books["Author"].str.contains(search, case=False)
    ]
    st.dataframe(filtered, use_container_width=True)

st.subheader("📖 Complete Book Collection")
st.dataframe(books, use_container_width=True)