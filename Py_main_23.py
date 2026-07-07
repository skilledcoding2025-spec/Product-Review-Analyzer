import streamlit as st

st.title("🎧 Product Review Analyzer")

# Fixed Product
st.header("Featured Product")

st.image(
    "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500",
    width=250
)

st.subheader("NovaTech - NovaBuds X1")
st.write("Wireless Earbuds with Noise Cancellation")

# Store reviews
if "reviews" not in st.session_state:
    st.session_state.reviews = {}

# Input section
st.header("Add Your Review")

reviewer_name = st.text_input(
    "Your Name"
)

rating = st.selectbox(
    "Rate the Product",
    [1, 2, 3, 4, 5]
)

review_text = st.text_area(
    "Write Your Review"
)

# Submit review
if st.button("Submit Review"):

    if reviewer_name != "" and review_text != "":

        st.session_state.reviews[
            reviewer_name
        ] = {

            "Rating": rating,
            "Review": review_text
        }

        st.success(
            "Review Added!"
        )

# Analysis Section
if st.session_state.reviews:

    st.header("📋 Customer Reviews")

    positive_words = [
        "good",
        "amazing",
        "excellent",
        "comfortable",
        "fast",
        "useful",
        "worth",
        "love",
        "best",
        "awesome"
    ]

    negative_words = [
        "bad",
        "poor",
        "waste",
        "slow",
        "broken",
        "expensive",
        "useless",
        "worst",
        "hate"
    ]

    positive_reviews = 0
    total_rating = 0

    # Show reviews
    for name, details in (
        st.session_state.reviews.items()
    ):

        st.write(
            f"👤 {name}"
        )

        st.write(
            f"⭐ Rating: "
            f"{details['Rating']}"
        )

        st.write(
            f"💬 Review: "
            f"{details['Review']}"
        )

        review = (
            details["Review"]
            .lower()
        )

        score = 0

        # Positive word check
        for word in positive_words:
            if word in review:
                score += 1

        # Negative word check
        for word in negative_words:
            if word in review:
                score -= 1

        # Rating analysis
        if details["Rating"] >= 4:
            score += 2

        elif details["Rating"] <= 2:
            score -= 2

        # Positive review count
        if score > 0:
            review_result = "✅ Positive"

            positive_reviews += 1

        else:
            review_result = "❌ Negative"

        st.write(review_result)

        st.write("---")

        total_rating += (
            details["Rating"]
        )

    # Final Analysis
    total_reviews = len(
        st.session_state.reviews
    )

    positive_percent = (
        positive_reviews /
        total_reviews
    ) * 100

    avg_rating = (
        total_rating /
        total_reviews
    )

    st.header("📊 Analysis")

    st.write(
        f"Total Reviews: "
        f"{total_reviews}"
    )

    st.write(
        f"Positive Reviews: "
        f"{positive_reviews}"
    )

    st.write(
        f"Positive Percentage: "
        f"{positive_percent:.1f}%"
    )

    st.write(
        f"Average Rating: "
        f"{avg_rating:.1f}"
    )

    # Recommendation
    if positive_percent > 75:

        st.success(
            "✅ Recommended Product"
        )

    else:

        st.error(
            "❌ Not Recommended"
        )