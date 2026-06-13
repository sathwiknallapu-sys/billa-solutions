import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

from modules.books import (
    add_book,
    get_books,
    search_books
)

from modules.members import (
    add_member,
    get_members
)

from modules.borrow import (
    issue_book,
    get_borrowed_books
)

from modules.rag import (
    get_answer
)

st.set_page_config(
    page_title="LibraAI",
    page_icon="📚",
    layout="wide"
)

DB_PATH = "database/library.db"

# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.title("📚 LibraAI")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Books",
        "Members",
        "Borrow Books",
        "Search Books",
        "AI Assistant"
    ]
)

# -----------------------------
# DASHBOARD
# -----------------------------

if menu == "Dashboard":

    st.title("📊 Library Dashboard")

    conn = sqlite3.connect(DB_PATH)

    total_books = pd.read_sql_query(
        "SELECT COUNT(*) total FROM books",
        conn
    )["total"][0]

    total_members = pd.read_sql_query(
        "SELECT COUNT(*) total FROM members",
        conn
    )["total"][0]

    total_borrowed = pd.read_sql_query(
        "SELECT COUNT(*) total FROM borrow_records",
        conn
    )["total"][0]

    col1, col2, col3 = st.columns(3)

    col1.metric("📚 Books", total_books)
    col2.metric("👤 Members", total_members)
    col3.metric("📖 Borrowed", total_borrowed)

    st.divider()

    category_df = pd.read_sql_query(
        """
        SELECT category,
        COUNT(*) as count
        FROM books
        GROUP BY category
        """,
        conn
    )

    if not category_df.empty:

        fig = px.pie(
            category_df,
            names="category",
            values="count",
            title="Books by Category"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    conn.close()

# -----------------------------
# BOOKS
# -----------------------------

elif menu == "Books":

    st.title("📚 Manage Books")

    with st.form("book_form"):

        title = st.text_input("Title")
        author = st.text_input("Author")
        category = st.text_input("Category")
        quantity = st.number_input(
            "Quantity",
            min_value=1,
            value=1
        )

        submit = st.form_submit_button(
            "Add Book"
        )

        if submit:

            add_book(
                title,
                author,
                category,
                quantity
            )

            st.success(
                "Book Added Successfully"
            )

    st.subheader("Book List")

    books = get_books()

    if books:

        df = pd.DataFrame(
            books,
            columns=[
                "ID",
                "Title",
                "Author",
                "Category",
                "Quantity",
                "Available"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

# -----------------------------
# MEMBERS
# -----------------------------

elif menu == "Members":

    st.title("👤 Member Management")

    with st.form("member_form"):

        name = st.text_input("Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")

        submit = st.form_submit_button(
            "Register Member"
        )

        if submit:

            add_member(
                name,
                email,
                phone
            )

            st.success(
                "Member Registered"
            )

    st.subheader("Members")

    members = get_members()

    if members:

        df = pd.DataFrame(
            members,
            columns=[
                "ID",
                "Name",
                "Email",
                "Phone"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

# -----------------------------
# BORROW
# -----------------------------

elif menu == "Borrow Books":

    st.title("📖 Borrow Book")

    member_id = st.number_input(
        "Member ID",
        min_value=1,
        step=1
    )

    book_id = st.number_input(
        "Book ID",
        min_value=1,
        step=1
    )

    if st.button("Issue Book"):

        issue_book(
            member_id,
            book_id
        )

        st.success(
            "Book Issued Successfully"
        )

    st.subheader("Borrow Records")

    records = get_borrowed_books()

    if records:

        df = pd.DataFrame(
            records,
            columns=[
                "Record ID",
                "Member ID",
                "Book ID",
                "Issue Date",
                "Due Date",
                "Return Date",
                "Status"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

# -----------------------------
# SEARCH
# -----------------------------

elif menu == "Search Books":

    st.title("🔍 Search Books")

    keyword = st.text_input(
        "Enter title, author or category"
    )

    if st.button("Search"):

        result = search_books(
            keyword
        )

        if result:

            df = pd.DataFrame(
                result,
                columns=[
                    "ID",
                    "Title",
                    "Author",
                    "Category",
                    "Quantity",
                    "Available"
                ]
            )

            st.dataframe(
                df,
                use_container_width=True
            )

        else:

            st.warning(
                "No Books Found"
            )

# -----------------------------
# AI ASSISTANT
# -----------------------------

elif menu == "AI Assistant":

    st.title("🤖 AI Library Assistant")

    question = st.text_input(
        "Ask a question"
    )

    if st.button("Get Answer"):

        answer, source = get_answer(
            question
        )

        st.success(answer)

        st.info(
            f"Source: {source}"
        )

        st.caption(
            "AI Safety Rule: Answers are generated only from library documents."
        )