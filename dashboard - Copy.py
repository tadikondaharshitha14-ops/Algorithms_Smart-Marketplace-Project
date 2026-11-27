
import streamlit as st
import pandas as pd
from pathlib import Path

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Smart Marketplace Dashboard",
    page_icon="🛒",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "products.csv"
RESULTS_DIR = BASE_DIR / "results"

# ---------------------------------
# CUSTOM DESIGN
# ---------------------------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
h1, h2, h3 {
    color: #17365d;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# LOAD PRODUCT DATA
# ---------------------------------

@st.cache_data
def load_products():
    return pd.read_csv(DATA_FILE)

try:
    products = load_products()
except Exception as error:
    st.error(f"Could not load products.csv: {error}")
    st.stop()

# ---------------------------------
# SIDEBAR
# ---------------------------------

st.sidebar.title("🛒 Smart Marketplace")
st.sidebar.caption("Search & Real-Time Analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Product Catalogue",
        "Product Search",
        "Analytics",
        "Algorithm Lab",
        "Session Progress"
    ]
)

st.sidebar.divider()
st.sidebar.success("Sessions 1–12 completed")
st.sidebar.caption("Project Dashboard")

# ---------------------------------
# DASHBOARD HOME
# ---------------------------------

if page == "Dashboard":

    st.title("🛒 Smart Marketplace Dashboard")
    st.write("Search and Real-Time Analytics System")
    st.caption("Project overview based on your completed work")

    total_products = len(products)
    total_stock = int(products["stock"].sum())
    available_products = int((products["stock"] > 0).sum())
    out_of_stock = int((products["stock"] == 0).sum())
    average_price = products["price"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Products", total_products)
    col2.metric("Available Products", available_products)
    col3.metric("Out of Stock", out_of_stock)
    col4.metric("Total Stock Units", total_stock)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Products by Category")
        category_data = products["category"].value_counts()
        st.bar_chart(category_data)

    with right:
        st.subheader("Stock Availability")
        stock_data = pd.DataFrame({
            "Status": ["Available", "Out of Stock"],
            "Products": [available_products, out_of_stock]
        }).set_index("Status")
        st.bar_chart(stock_data)

    st.subheader("Recent Catalogue Preview")
    st.dataframe(products.head(10), use_container_width=True)

    st.info(
        f"Average product price: ₹{average_price:,.2f}"
    )

# ---------------------------------
# PRODUCT CATALOGUE
# ---------------------------------

elif page == "Product Catalogue":

    st.title("📦 Product Catalogue")
    st.write("View and filter products from your CSV dataset.")

    categories = ["All"] + sorted(
        products["category"].dropna().unique().tolist()
    )

    selected_category = st.selectbox(
        "Select Category",
        categories
    )

    if selected_category != "All":
        filtered = products[
            products["category"] == selected_category
        ]
    else:
        filtered = products.copy()

    stock_filter = st.selectbox(
        "Stock Filter",
        ["All", "Available", "Out of Stock"]
    )

    if stock_filter == "Available":
        filtered = filtered[filtered["stock"] > 0]
    elif stock_filter == "Out of Stock":
        filtered = filtered[filtered["stock"] == 0]

    st.metric("Matching Products", len(filtered))

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

# ---------------------------------
# PRODUCT SEARCH
# ---------------------------------

elif page == "Product Search":

    st.title("🔍 Product Search")
    st.write("Search products using their title, category or description.")

    search_text = st.text_input(
        "Enter product name or keyword",
        placeholder="Example: Laptop, Mobile, Wireless..."
    )

    if search_text:

        result = products[
            products.astype(str).apply(
                lambda column: column.str.contains(
                    search_text,
                    case=False,
                    na=False
                )
            ).any(axis=1)
        ]

        st.success(f"{len(result)} matching products found")

        if not result.empty:
            st.dataframe(
                result,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.warning("No matching products found.")

    else:
        st.info("Enter a keyword to search the catalogue.")

# ---------------------------------
# ANALYTICS
# ---------------------------------

elif page == "Analytics":

    st.title("📊 Marketplace Analytics")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Price by Product")
        price_chart = products.set_index("title")[["price"]]
        st.bar_chart(price_chart)

    with col2:
        st.subheader("Stock by Category")
        stock_chart = (
            products.groupby("category")["stock"]
            .sum()
        )
        st.bar_chart(stock_chart)

    st.subheader("Category Statistics")

    category_stats = products.groupby("category").agg(
        Product_Count=("id", "count"),
        Total_Stock=("stock", "sum"),
        Average_Price=("price", "mean")
    ).reset_index()

    category_stats["Average_Price"] = (
        category_stats["Average_Price"].round(2)
    )

    st.dataframe(
        category_stats,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Inventory Summary")

    st.write(
        f"Total inventory units: {products['stock'].sum()}"
    )

    st.write(
        f"Out-of-stock products: {(products['stock'] == 0).sum()}"
    )

    st.write(
        f"Highest product price: ₹{products['price'].max():,.2f}"
    )

# ---------------------------------
# ALGORITHM LAB
# ---------------------------------

elif page == "Algorithm Lab":

    st.title("⚙️ Advanced Data Structures Lab")
    st.write("Explore concepts covered in Sessions 7–12.")

    topic = st.selectbox(
        "Choose an algorithm",
        [
            "Range Queries and Lazy Updates",
            "Persistent Data Structures",
            "Suffix Array and LCP",
            "Suffix Automaton",
            "Heavy-Light Decomposition",
            "Link-Cut Tree",
            "Mo's Algorithm",
            "Square-Root Decomposition"
        ]
    )

    if topic == "Range Queries and Lazy Updates":
        st.subheader("Session 7")
        st.write("Fenwick Tree and Lazy Segment Tree")
        st.write("Used for efficient range queries and updates.")
        values = [10, 20, 30, 40, 50]
        st.write("Sample values:", values)
        st.write("Range sum from index 1 to 3:",
                 sum(values[1:4]))
        st.info("Your Session 7 program includes randomized tests.")

    elif topic == "Persistent Data Structures":
        st.subheader("Session 8")
        st.write("Path-copying Persistent Binary Search Tree")
        st.write("Old versions remain available after updates.")

        versions = {
            "Version 0": [10, 20, 30],
            "Version 1": [10, 20, 30, 40],
            "Version 2": [10, 20, 30, 40, 50]
        }

        for name, data in versions.items():
            st.write(f"**{name}:** {data}")

    elif topic == "Suffix Array and LCP":
        st.subheader("Session 9")

        word = st.text_input(
            "Enter a word",
            value="banana",
            key="suffix_word"
        )

        if word:
            suffixes = sorted(
                range(len(word)),
                key=lambda i: word[i:]
            )

            st.write("Suffix Array:", suffixes)

            lcp = [0]

            for i in range(1, len(suffixes)):
                a = word[suffixes[i - 1]:]
                b = word[suffixes[i]:]

                count = 0
                while (
                    count < min(len(a), len(b))
                    and a[count] == b[count]
                ):
                    count += 1

                lcp.append(count)

            st.write("LCP Array:", lcp)

    elif topic == "Suffix Automaton":
        st.subheader("Session 10")
        st.write("Suffix Automaton demonstration")
        st.write("Original string: banana")

        pattern = st.text_input(
            "Enter a pattern",
            value="ana",
            key="sam_pattern"
        )

        if pattern:
            found = pattern in "banana"
            if found:
                st.success("Pattern found in banana.")
            else:
                st.warning("Pattern not found.")

        st.caption(
            "Pattern check shown here is a simple substring check. "
            "Your Session 10 file contains the Suffix Automaton implementation."
        )

    elif topic == "Heavy-Light Decomposition":
        st.subheader("Session 11")
        st.write("Heavy-Light Decomposition")
        st.write("Used to break tree paths into smaller segments.")
        st.write("Demonstration path: [4, 2, 1, 3, 7]")
        st.write("Path sum from your session output: 170")

    elif topic == "Link-Cut Tree":
        st.subheader("Session 11")
        st.write("Link-Cut Tree")
        st.write("Supports dynamic tree link and cut demonstrations.")
        st.write("Your Session 11 program demonstrates link and cut operations.")

    elif topic == "Mo's Algorithm":
        st.subheader("Session 12")
        st.write("Offline range query processing")

        sample = [1, 2, 1, 3, 2, 4, 3, 1]
        st.write("Sample array:", sample)

        left = st.number_input(
            "Left index",
            min_value=0,
            max_value=len(sample) - 1,
            value=0
        )

        right = st.number_input(
            "Right index",
            min_value=int(left),
            max_value=len(sample) - 1,
            value=3
        )

        answer = len(set(sample[int(left):int(right) + 1]))

        st.metric("Distinct Elements", answer)

        st.caption(
            "This interactive example directly counts distinct values. "
            "Your Session 12 file contains the Mo's Algorithm implementation."
        )

    elif topic == "Square-Root Decomposition":
        st.subheader("Session 12")
        st.write("Square-Root Decomposition")
        st.write("Divides an array into smaller blocks.")
        sample = [3, 4, 6, 4]
        st.write("Sample block sums:", sample)
        st.metric("Total Sum", sum(sample))

# ---------------------------------
# SESSION PROGRESS
# ---------------------------------

elif page == "Session Progress":

    st.title("📚 Project Session Progress")
    st.write("Check your project files and saved results.")

    session_descriptions = {
        1: "Project introduction and product data",
        2: "Product catalogue operations",
        3: "Search and data structure operations",
        4: "Hashing and collision demonstrations",
        5: "Profiling-driven optimization",
        6: "Performance and project evaluation",
        7: "Fenwick Tree and Lazy Segment Tree",
        8: "Persistent Data Structures",
        9: "Suffix Array and LCP",
        10: "Suffix Automaton",
        11: "HLD and Link-Cut Tree demonstrations",
        12: "Mo's Algorithm and Square-Root Decomposition"
    }

    completed = 0

    for number in range(1, 13):

        script = BASE_DIR / f"session{number}.py"
        notes = BASE_DIR / f"session{number}_notes.txt"
        viva = BASE_DIR / f"session{number}_viva.txt"
        output = RESULTS_DIR / f"session{number}_output.txt"

        # Session 1 has an additional cost example.
        script_exists = script.exists()

        if number == 1:
            script_exists = (
                script_exists
                and (BASE_DIR / "session1_cost.py").exists()
            )

        files_present = (
            script_exists
            and notes.exists()
            and viva.exists()
            and output.exists()
        )

        if files_present:
            completed += 1
            status = "✅ Completed"
        else:
            status = "⚠️ Some files missing"

        with st.expander(
            f"Session {number}: {session_descriptions[number]} — {status}"
        ):
            st.write("Python file:", "Available" if script_exists else "Missing")
            st.write("Notes:", "Available" if notes.exists() else "Missing")
            st.write("Viva:", "Available" if viva.exists() else "Missing")
            st.write("Output:", "Available" if output.exists() else "Missing")

            if output.exists():
                if st.button(
                    f"View Session {number} Output",
                    key=f"output_{number}"
                ):
                    st.code(
                        output.read_text(encoding="utf-8", errors="replace")
                    )

    st.divider()

    col1, col2 = st.columns(2)
    col1.metric("Completed Sessions", f"{completed}/12")
    col2.metric(
        "Progress",
        f"{completed / 12 * 100:.1f}%"
    )

    st.progress(completed / 12)

    if completed == 12:
        st.success("All 12 sessions and their required files are present!")

# ---------------------------------
# FOOTER
# ---------------------------------

st.sidebar.divider()
st.sidebar.caption("Smart Marketplace Project")
st.sidebar.caption("Advanced Data Structures")
st.sidebar.caption("Sessions 1–12")
