import streamlit as st
import pickle
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import zipfile
import os

# ===================================================
# PAGE CONFIG
# ===================================================

st.set_page_config(
    page_title="Book Recommendation System",
    page_icon="📚",
    layout="wide"
)

# ===================================================
# EXTRACT ZIP FILES
# ===================================================

if os.path.exists("model.zip") and not os.path.exists("popular.pkl"):
    with zipfile.ZipFile("model.zip", "r") as zip_ref:
        zip_ref.extractall(".")

if os.path.exists("dataset.zip") and not os.path.exists("Books.csv"):
    with zipfile.ZipFile("dataset.zip", "r") as zip_ref:
        zip_ref.extractall(".")

# ===================================================
# LOAD FILES
# ===================================================

popular_df = pickle.load(
    open('popular.pkl', 'rb')
)

pt = pickle.load(
    open('pivot.pkl', 'rb')
)

similarity_scores = pickle.load(
    open('similarity.pkl', 'rb')
)

books = pickle.load(
    open('books.pkl', 'rb')
)

content_similarity = pickle.load(
    open('content_similarity.pkl', 'rb')
)

# ===================================================
# ALIGN BOOKS AND CONTENT_SIMILARITY
# ===================================================
books = books.reset_index(
    drop=True
)

books = books.iloc[
    :len(content_similarity)
]
# ===================================================
# REMOVE DUPLICATES
# ===================================================

books = books.drop_duplicates(
    subset='Book-Title'
).reset_index(drop=True)

# ===================================================
# CONTENT INDICES
# ===================================================

indices = pd.Series(
    books.index,
    index=books['Book-Title']
)

# ===================================================
# COLLABORATIVE FILTERING
# ===================================================

def collaborative_recommend(book_name):

    try:

        matching_books = [
            title
            for title in pt.index
            if title.lower() == book_name.lower()
        ]

        if len(matching_books) == 0:
            return []

        book_name = matching_books[0]

        index = np.where(
            pt.index == book_name
        )[0][0]

        similar_books = sorted(
            list(
                enumerate(
                    similarity_scores[index]
                )
            ),
            key=lambda x: x[1],
            reverse=True
        )[1:6]

        recommendations = []

        for book in similar_books:

            recommendations.append(
                pt.index[book[0]]
            )

        return recommendations

    except Exception as e:

        st.error(
            f"Collaborative Model Error: {e}"
        )

        return []

# ===================================================
# CONTENT BASED FILTERING
# ===================================================

def content_recommend(book_name):

    try:

        matching_books = [
            title
            for title in indices.index
            if title.lower() == book_name.lower()
        ]

        if len(matching_books) == 0:
            return []

        book_name = matching_books[0]

        idx = indices[book_name]

        if isinstance(idx, pd.Series):
            idx = idx.iloc[0]

        sim_scores = list(
            enumerate(
                content_similarity[idx]
            )
        )

        sim_scores = sorted(
            sim_scores,
            key=lambda x: x[1],
            reverse=True
        )[1:6]

        book_indices = [
            i[0]
            for i in sim_scores
        ]

        recommendations = list(
            books.iloc[
                book_indices
            ]['Book-Title']
        )

        return recommendations

    except Exception as e:

        st.error(
            f"Content Model Error: {e}"
        )

        return []

# ===================================================
# HYBRID RECOMMENDATION
# ===================================================

def hybrid_recommend(book_name):

    collab = collaborative_recommend(
        book_name
    )

    content = content_recommend(
        book_name
    )

    recommendations = list(
        dict.fromkeys(
            collab + content
        )
    )

    return recommendations[:10]

# ===================================================
# SIDEBAR
# ===================================================

st.sidebar.title("📚 About")

st.sidebar.info(
    """
    Book Recommendation System

    Models Used:\n
    • Popularity Based\n
    • Collaborative Filtering\n
    • Content Based\n
    • Hybrid Recommendation

    Technologies:
    • Python\n
    • Pandas\n
    • Scikit-Learn\n
    • Streamlit
    """
)

# ===================================================
# TITLE
# ===================================================

st.title(
    "📚 Book Recommendation System"
)

st.markdown(
    "### Hybrid Recommendation Engine"
)

# ===================================================
# KPI CARDS
# ===================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Books",
        len(
            books['Book-Title']
            .unique()
        )
    )

with col2:
    st.metric(
        "Popular Books",
        len(popular_df)
    )

with col3:
    st.metric(
        "Collaborative Books",
        len(pt.index)
    )

# ===================================================
# TOP BOOKS TABLE
# ===================================================

st.subheader(
    "🔥 Top Popular Books"
)

st.dataframe(
    popular_df.head(10)
)

# ===================================================
# TOP BOOKS CHART
# ===================================================

st.subheader(
    "📊 Top Rated Books"
)

top_books = popular_df.head(10)

fig, ax = plt.subplots(
    figsize=(10, 5)
)

ax.barh(
    top_books.index,
    top_books['avg_rating']
)

ax.set_xlabel(
    "Average Rating"
)

ax.set_ylabel(
    "Book Title"
)

st.pyplot(fig)

# ===================================================
# BOOK SELECTION
# ===================================================

st.subheader("🔍 Get Recommendations")

book_list = sorted(
    list(
        set(
            books['Book-Title']
        ).intersection(
            set(pt.index)
        )
    )
)

selected_book = st.selectbox(
    "Select a Book",
    book_list
)

typed_book = st.text_input(
    "Or Enter Book Name Manually"
)

def find_book(user_input):

    user_input = user_input.strip().lower()

    matches = [
        book
        for book in book_list
        if user_input in book.lower()
    ]

    return matches


# ===================================================
# RECOMMEND BUTTON
# ===================================================

if st.button("Recommend Books"):

    book_name = selected_book

    if typed_book.strip():

        matches = find_book(
            typed_book.strip()
        )

        if len(matches) == 0:

            st.error(
                "❌ Book not found in database."
            )

            st.stop()

        st.write("### Matching Books")

        for match in matches[:10]:

            st.write(
                f"📖 {match}"
            )

        book_name = matches[0]

    recommendations = hybrid_recommend(
        book_name
    )

    st.subheader(
        "📖 Recommended Books"
    )

    if len(recommendations) == 0:

        st.warning(
            "No recommendations found."
        )

    else:

        for i, book in enumerate(
            recommendations,
            start=1
        ):

            st.success(
                f"{i}. {book}"
            )
# ===================================================
# MODEL COMPARISON
# ===================================================

st.subheader(
    "📈 Model Comparison"
)

comparison_df = pd.DataFrame({
    'Model':[
        'Popularity Based',
        'Collaborative Filtering',
        'Content Based',
        'Hybrid'
    ],
    'Coverage (%)':[
        1.01,
        0.45,
        100,
        100
    ],
    'Personalization':[
        'Low',
        'Medium',
        'High',
        'High'
    ]
})

st.dataframe(
    comparison_df
)

# ===================================================
# FOOTER
# ===================================================

st.markdown("---")

st.markdown(
    """
    ### 
    Book Recommendation System

    Developed by **Suyash Pokharkar**
    """
)