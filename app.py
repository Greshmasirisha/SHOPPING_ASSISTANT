import streamlit as st
import random

# ------------------ PAGE SETUP ------------------
st.set_page_config(page_title="AI Shopping Assistant", layout="wide")

st.title("🛍️ AI Shopping Assistant")
st.caption("Smart shopping with AI recommendations ✨")

# ------------------ DARK MODE ------------------
dark_mode = st.toggle("🌙 Dark Mode")

if dark_mode:
    st.markdown("""
        <style>
        .stApp {
            background-color: #0E1117;
        }

        h1, h2, h3, h4, h5, h6, p, div, span, label {
            color: white !important;
        }

        .stTextInput input {
            background-color: #262730;
            color: white;
        }

        .stSelectbox div {
            background-color: #262730;
            color: white;
        }

        .stButton button {
            background-color: #262730;
            color: white;
            border-radius: 8px;
        }
        </style>
    """, unsafe_allow_html=True)

# ------------------ INPUT ------------------
user_input = st.text_input("🔍 Search for products")

# ------------------ PLATFORM ------------------
platform = st.selectbox(
    "🛒 Choose Platform",
    ["Amazon", "Flipkart", "Myntra", "Meesho", "Ajio", "Snapdeal"]
)

# ------------------ FILTERS ------------------
st.subheader("🎯 Filter by Category")

col1, col2, col3, col4 = st.columns(4)

if "filter" not in st.session_state:
    st.session_state.filter = None

with col1:
    if st.button("👨 Men"):
        st.session_state.filter = "men"

with col2:
    if st.button("👩 Women"):
        st.session_state.filter = "women"

with col3:
    if st.button("🧒 Kids"):
        st.session_state.filter = "kids"

with col4:
    if st.button("👜 Accessories"):
        st.session_state.filter = "accessories"

filter_type = st.session_state.filter

# ------------------ SORTING ------------------
sort_option = st.selectbox(
    "💰 Sort by Price",
    ["Default", "Low to High", "High to Low"]
)

# ------------------ FUNCTIONS ------------------

def detect_category(query, filter_type=None):
    query = query.lower()
    if filter_type:
        return f"{filter_type} {query}"
    return query


def get_image(query):
    return f"https://source.unsplash.com/400x400/?{query}"


def get_platform_link(query, platform):
    q = query.replace(" ", "+")

    if platform == "Amazon":
        return f"https://www.amazon.in/s?k={q}"
    elif platform == "Flipkart":
        return f"https://www.flipkart.com/search?q={q}"
    elif platform == "Myntra":
        return f"https://www.myntra.com/{q}"
    elif platform == "Meesho":
        return f"https://www.meesho.com/search?q={q}"
    elif platform == "Ajio":
        return f"https://www.ajio.com/search/?text={q}"
    elif platform == "Snapdeal":
        return f"https://www.snapdeal.com/search?keyword={q}"

    return "#"


def get_products(query):
    products = []

    for i in range(6):
        price = random.randint(500, 2000)

        products.append({
            "name": f"{query.title()} Style {i+1}",
            "price": price,
            "image": get_image(query + " fashion"),
            "link": get_platform_link(query, platform)
        })

    return products


# ------------------ MAIN ------------------

if user_input:
    final_query = detect_category(user_input, filter_type)

    st.success(f"Showing results for: {final_query} on {platform}")

    products = get_products(final_query)

    # Sorting
    if sort_option == "Low to High":
        products = sorted(products, key=lambda x: x["price"])
    elif sort_option == "High to Low":
        products = sorted(products, key=lambda x: x["price"], reverse=True)

    # ------------------ DISPLAY ------------------
    st.subheader("✨ Recommended for you")

    cols = st.columns(3)

    for i, product in enumerate(products):
        with cols[i % 3]:
            st.image(product["image"], use_container_width=True)
            st.write(f"**{product['name']}**")

            # ✅ CLEAN PRICE (no pink)
            st.markdown(
                f"<h3 style='color:#00C853;'>₹{product['price']}</h3>",
                unsafe_allow_html=True
            )

            st.markdown(f"[🛒 Buy Now]({product['link']})")

else:
    st.info("Start typing to explore products 👆")