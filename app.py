# app.py
import streamlit as st

st.set_page_config(page_title="Hybrid Recommendation System", layout="centered")

st.title("🎯 Hybrid Recommendation System")
st.subheader("Select your interest and get personalized recommendations!")

# Category Selector
category = st.selectbox("Choose a category", ["Movies", "Books", "Food", "Clothing", "Restaurants"])

if category == "Movies":
    st.info("Movie recommendations coming soon...")
elif category == "Books":
    st.info("Book recommendations coming soon...")
elif category == "Food":
    st.info("Food recommendations coming soon...")
elif category == "Clothing":
    st.info("Clothing recommendations coming soon...")
elif category == "Restaurants":
    st.info("Restaurant recommendations coming soon...")

st.markdown("---")
st.caption("🚀 Built with Streamlit | AI-based Recommendations")
