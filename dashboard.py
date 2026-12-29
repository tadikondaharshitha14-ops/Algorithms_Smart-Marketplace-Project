

import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# SMART MARKETPLACE - PROFESSIONAL DASHBOARD
# ==========================================

st.set_page_config(
    page_title="Smart Marketplace | Admin",
    page_icon="ðŸ›ï¸",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "products.csv"
RESULTS_DIR = BASE_DIR / "results"
# ==========================================
# SESSION OUTPUT DISPLAY FUNCTION
# ==========================================

def display_session_output(session_number):

    output_file = RESULTS_DIR / f"session{session_number}_output.txt"

    if output_file.exists():

        with st.expander(
            f"View Session {session_number} Complete Output",
            expanded=False
        ):

            output_text = output_file.read_text(encoding="utf-16")

            st.code(output_text, language="text")

    else:

        st.warning(
            f"Session {session_number} output file not found."
        )

# ==========================================
# CUSTOM CSS DESIGN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f4f6fb;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a35, #192b50);
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #c5d0e5 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #354564;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #172554;
    margin-bottom: 4px;
}

.sub-title {
    color: #718096;
    font-size: 14px;
    margin-bottom: 24px;
}

.hero {
    background: linear-gradient(120deg, #172554, #3155a6, #6578d8);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h2 {
    color: white;
    font-size: 27px;
    margin-bottom: 8px;
}

.hero p {
    color: #e0e7ff;
    font-size: 14px;
}

.metric-card {
    background: white;
    border: 1px solid #e8edf5;
    border-radius: 15px;
    padding: 19px;
    min-height: 125px;
    box-shadow: 0 4px 15px rgba(30, 50, 90, 0.04);
}

.metric-label {
    color: #718096;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #172554;
    font-size: 27px;
    font-weight: 800;
    margin-top: 10px;
}

.metric-icon {
    font-size: 23px;
}

.section-heading {
    color: #172554;
    font-size: 20px;
    font-weight: 750;
    margin-top: 18px;
    margin-bottom: 12px;
}

.panel {
    background: white;
    border: 1px solid #e8edf5;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 16px;
}

.small-muted {
    color: #718096;
    font-size: 13px;
}

div[data-testid="stDataFrame"] {
    border-radius: 12px;
}

.stButton button {
    border-radius: 9px;
    font-weight: 600;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_products():
    return pd.read_csv(DATA_FILE)

try:
    products = load_products()
except Exception as error:
    st.error(f"Unable to load product data: {error}")
    st.stop()

required_columns = {
    "id", "title", "description",
    "category", "price", "stock", "version"
}

if not required_columns.issubset(products.columns):
    st.error("The product CSV does not contain all expected columns.")
    st.stop()

# ==========================================
# PRODUCT IMAGE URLS
# ==========================================

product_images = {
    "Dell Laptop": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600",
    "HP Laptop": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=600",
    "Lenovo Laptop": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=600",
    "Samsung Mobile": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=600",
    "iPhone": "https://images.unsplash.com/photo-1512499617640-c74ae3a79d37?w=600",
    "Mouse": "https://images.unsplash.com/photo-1527814050087-3793815479db?w=600",
    "Keyboard": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600",
    "Asus Laptop": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600",
    "Tablet": "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=600",
    "Monitor": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=600",
    "Acer Laptop": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=600",
    "Headphones": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600",
    "MSI Laptop": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=600",
    "Lenovo ThinkPad": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600",
    "Smart Watch": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600",
    "Camera": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=600",
    "Printer": "https://images.unsplash.com/photo-1612815154858-60aa4c59eaa6?w=600",
    "HP Pavilion": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=600",
    "Speaker": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=600",
    "Power Bank": "https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=600"
}



# ==========================================
# COMMON VALUES
# ==========================================

total_products = len(products)
total_stock = int(products["stock"].sum())
available = int((products["stock"] > 0).sum())
out_of_stock = int((products["stock"] == 0).sum())
categories = products["category"].nunique()
average_price = products["price"].mean()
inventory_value = (products["price"] * products["stock"]).sum()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("# Smart Marketplace Search and Real Time Analytics System")
    st.caption("SEARCH AND REAL TIME ANALYTICS SYSTEM")

    st.divider()

    page = st.radio(
        "MAIN MENU",
                [
            "Overview",
            "Product Catalogue",
            "Product Search",
            "Analytics",
            "Algorithm Lab",
            "CO4 - Advanced Vector Search",
            "Session Progress"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### PROJECT STATUS")
    st.success("24 Sessions Completed")

    st.markdown(
        "<p style='font-size:12px;color:#c5d0e5'>"
        "Smart Marketplace<br>"
        "Probabilistic Data Structures<br>"
        "Project Dashboard"
        "</p>",
        unsafe_allow_html=True
    )


# ==========================================
# REUSABLE METRIC CARD
# ==========================================

def metric_card(icon, label, value, detail):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="small-muted">{detail}</div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.markdown(
        '<div class="main-title">Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Welcome to Smart Marketplace Search and Real Time Analytics System.</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
    <div class="hero">
        <h2>Welcome to Smart Marketplace Search and Real Time Analytics System 👋</h2>
        <p>Manage products, explore search operations and monitor marketplace analytics.</p>
       <p><b>Probabilistic Data Structures and Vector Search | Sessions 1–24</b></p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("ðŸ›’", "TOTAL PRODUCTS", f"{total_products}", "Products in catalogue")

    with c2:
        metric_card("ðŸ“¦", "AVAILABLE PRODUCTS", f"{available}", "Products with stock")

    with c3:
        metric_card("âš ï¸", "OUT OF STOCK", f"{out_of_stock}", "Products unavailable")

    with c4:
        metric_card("ðŸ·ï¸", "CATEGORIES", f"{categories}", "Product categories")

    st.markdown(
        '<div class="section-heading">Marketplace Analytics</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Products by Category")

        category_counts = products["category"].value_counts()
        st.bar_chart(category_counts)

        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Inventory by Category")

        inventory = products.groupby("category")["stock"].sum()
        st.bar_chart(inventory)

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Inventory Summary</div>',
        unsafe_allow_html=True
    )

    a, b = st.columns(2)

    with a:
        st.metric("Total Stock Units", f"{total_stock:,}")

    with b:
        st.metric("Inventory Value", f"â‚¹{inventory_value:,.0f}")

    st.markdown(
        '<div class="section-heading">Featured Products</div>',
        unsafe_allow_html=True
    )

    
                
    st.dataframe(
        products.sort_values("price", ascending=False).head(5),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# PRODUCT CATALOGUE
# ==========================================

elif page == "Product Catalogue":

    st.markdown(
        '<div class="main-title">Product Catalogue</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Browse and filter the marketplace product database.</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    with c1:
        category = st.selectbox(
            "Choose Category",
            ["All"] + sorted(products["category"].unique().tolist())
        )

    with c2:
        stock_status = st.selectbox(
            "Stock Status",
            ["All", "Available", "Out of Stock"]
        )

    filtered = products.copy()

    if category != "All":
        filtered = filtered[filtered["category"] == category]

    if stock_status == "Available":
        filtered = filtered[filtered["stock"] > 0]
    elif stock_status == "Out of Stock":
        filtered = filtered[filtered["stock"] == 0]

    st.metric("Matching Products", len(filtered))

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# ==========================================
# PRODUCT SEARCH
# ==========================================

elif page == "Product Search":
    st.markdown(
        '<div class="main-title">Product Search</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Find products by name, description or category.</div>',
        unsafe_allow_html=True
    )

    keyword = st.text_input(
        "Search Marketplace",
        placeholder="Try Dell Laptop, Mobile, Wireless..."
    )

    if keyword.strip():

        mask = products[
            ["title", "description", "category"]
        ].apply(
            lambda column: column.str.contains(
                keyword,
                case=False,
                na=False,
                regex=False
            )
        ).any(axis=1)

        result = products[mask]

        st.success(f"{len(result)} matching products found")

        if not result.empty:

            for _, product in result.iterrows():

                with st.container(border=True):

                    image_col, details_col = st.columns([1, 2])

                    with image_col:
                        image_url = product_images.get(product["title"])

                        if image_url:
                            st.image(
                                image_url,
                                caption=product["title"],
                                use_container_width=True
                            )

                    with details_col:
                        st.subheader(product["title"])
                        st.write(product["description"])
                        st.write("Category:", product["category"])
                        st.write("Price: ₹", f'{product["price"]:,.0f}')
                        st.write("Available Stock:", product["stock"])

        else:
            st.warning("No products found. Try another keyword.")

    else:
        st.info("Enter a product name or keyword to start searching.")
# ANALYTICS PAGE
# ==========================================

elif page == "Analytics":

    st.markdown(
        '<div class="main-title">Marketplace Analytics</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Explore product pricing, inventory and category performance.</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Average Price", f"â‚¹{average_price:,.2f}")

    with c2:
        st.metric("Highest Price", f"â‚¹{products['price'].max():,.0f}")

    with c3:
        st.metric("Total Inventory Units", f"{total_stock:,}")

    left, right = st.columns(2)

    with left:
        st.subheader("Product Price Comparison")
        price_data = products.set_index("title")[["price"]]
        st.bar_chart(price_data)

    with right:
        st.subheader("Stock by Category")
        stock_data = products.groupby("category")["stock"].sum()
        st.bar_chart(stock_data)

    st.subheader("Category Performance")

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

    st.subheader("Inventory Value by Product")

    inventory_data = products[
        ["title", "price", "stock"]
    ].copy()

    inventory_data["Inventory_Value"] = (
        inventory_data["price"] * inventory_data["stock"]
    )

    st.dataframe(
        inventory_data.sort_values(
            "Inventory_Value",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# ALGORITHM LAB
# ==========================================

elif page == "Algorithm Lab":

    st.markdown(
        '<div class="main-title">Probabilistic Data Structures Lab</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Explore the concepts implemented or demonstrated in Sessions 13â€“18.</div>',
        unsafe_allow_html=True
    )

    topic = st.selectbox(
        "Select Algorithm",
        [
            "Fenwick Tree and Lazy Segment Tree",
            "Persistent Data Structures",
            "Suffix Array and LCP",
            "Suffix Automaton",
            "Heavy-Light Decomposition",
            "Link-Cut Tree",
                       "Mo's Algorithm",
            "Square-Root Decomposition",
            "Bloom Filter",
            "HyperLogLog",
            "Count-Min Sketch",
            "t-digest Latency Percentiles",
            "MinHash, LSH and SimHash",
            "Heavy Hitters"
        ]
    )

    st.divider()

    if topic == "Fenwick Tree and Lazy Segment Tree":

        st.subheader("Session 7 | Range Queries")

        values = [10, 20, 30, 40, 50]

        st.write("Sample array:", values)

        left = st.number_input(
            "Left Index",
            min_value=0,
            max_value=4,
            value=1,
            key="fenwick_left"
        )

        right = st.number_input(
            "Right Index",
            min_value=int(left),
            max_value=4,
            value=3,
            key="fenwick_right"
        )

        answer = sum(values[int(left):int(right) + 1])

        st.metric("Range Sum", answer)

        st.info(
            "Your Session 7 implementation covers Fenwick Tree, "
            "Lazy Segment Tree and randomized testing."
        )

    elif topic == "Persistent Data Structures":

        st.subheader("Session 8 | Persistent Catalogue Snapshots")

        versions = {
            "Version 0": [10, 20, 30],
            "Version 1": [10, 20, 30, 40],
            "Version 2": [10, 20, 30, 40, 50]
        }

        for name, data in versions.items():
            st.write(f"**{name}:** {data}")

        st.info(
            "Path-copying preserves earlier versions while creating "
            "new versions after updates. These are illustrative snapshots."
        )

    elif topic == "Suffix Array and LCP":

        st.subheader("Session 9 | Suffix Array")

        word = st.text_input(
            "Enter a string",
            value="banana",
            key="suffix_input"
        )

        if word:

            suffix_array = sorted(
                range(len(word)),
                key=lambda i: word[i:]
            )

            lcp = [0]

            for i in range(1, len(suffix_array)):

                first = word[suffix_array[i - 1]:]
                second = word[suffix_array[i]:]

                count = 0

                while (
                    count < min(len(first), len(second))
                    and first[count] == second[count]
                ):
                    count += 1

                lcp.append(count)

            st.write("Suffix Array:", suffix_array)
            st.write("LCP Array:", lcp)

            st.caption(
                "This interactive demonstration uses Python sorting "
                "to construct the suffix array."
            )

    elif topic == "Suffix Automaton":

        st.subheader("Session 10 | Suffix Automaton")

        word = st.text_input(
            "Original String",
            value="banana",
            key="sam_word"
        )

        pattern = st.text_input(
            "Search Pattern",
            value="ana",
            key="sam_pattern"
        )

        if pattern:
            if pattern in word:
                st.success("Pattern found!")
            else:
                st.warning("Pattern not found.")

        st.info(
            "This is a simple substring-search demonstration. "
            "Your Session 10 Python file contains the Suffix Automaton implementation."
        )

    elif topic == "Heavy-Light Decomposition":

        st.subheader("Session 11 | Heavy-Light Decomposition")

        st.write("Demonstration path: 4 â†’ 2 â†’ 1 â†’ 3 â†’ 7")

        st.metric("Path Sum from Session Output", 170)

        st.info(
            "HLD breaks a tree path into smaller chains to support "
            "efficient path queries."
        )

    elif topic == "Link-Cut Tree":

        st.subheader("Session 11 | Link-Cut Tree")

        st.write("Your session demonstrates dynamic tree operations.")

        st.code(
            "Link node 6 to node 3\n"
            "Cut node 5 from node 2"
        )

        st.info(
            "Link-Cut Trees support dynamic link and cut operations. "
            "This panel explains your guided demonstration."
        )

    elif topic == "Mo's Algorithm":

        st.subheader("Session 12 | Distinct Range Queries")

        sample = [1, 2, 1, 3, 2, 4, 3, 1]

        st.write("Sample array:", sample)

        left = st.number_input(
            "Start Index",
            min_value=0,
            max_value=7,
            value=0,
            key="mo_left"
        )

        right = st.number_input(
            "End Index",
            min_value=int(left),
            max_value=7,
            value=3,
            key="mo_right"
        )

        selected = sample[int(left):int(right) + 1]

        st.metric("Distinct Elements", len(set(selected)))

        st.info(
            "This interactive example counts distinct values directly. "
            "Your Session 12 file implements Mo's Algorithm."
        )

    elif topic == "Square-Root Decomposition":

        st.subheader("Session 12 | Square-Root Decomposition")

        sample = [3, 4, 6, 4]

        st.write("Sample block sums:", sample)

        st.metric("Total Sum", sum(sample))

        st.info(
            "Square-root decomposition divides data into blocks "
            "to make range operations more efficient."
        )


# ==========================================

    elif topic == "Bloom Filter":

        st.subheader("Session 13 | Bloom Filter")

        st.write(
            "Membership checking, false-positive measurement, "
            "scalable Bloom Filter and Cuckoo Filter."
        )

        display_session_output(13)

    elif topic == "HyperLogLog":

        st.subheader("Session 14 | HyperLogLog")

        st.write(
            "Approximate distinct visitor counting and "
            "register memory comparison."
        )

        display_session_output(14)

    elif topic == "Count-Min Sketch":

        st.subheader("Session 15 | Count-Min Sketch")

        st.write(
            "Search frequency estimation, collision testing "
            "and memory comparison."
        )

        display_session_output(15)

    elif topic == "t-digest Latency Percentiles":

        st.subheader("Session 16 | t-digest")

        st.write(
            "Latency percentile estimation, compression "
            "comparison and rank error."
        )

        display_session_output(16)

    elif topic == "MinHash, LSH and SimHash":

        st.subheader("Session 17 | Similarity and Duplicate Detection")

        st.write(
            "Product similarity using Jaccard, MinHash, "
            "Locality-Sensitive Hashing and SimHash."
        )

        display_session_output(17)

    elif topic == "Heavy Hitters":

        st.subheader("Session 18 | Heavy Hitters")

        st.write(
            "Misra-Gries, Space-Saving, top product frequencies "
            "and approximation comparison."
        )

        display_session_output(18)

elif page == "CO4 - Advanced Vector Search":

    st.markdown(
        '<div class="main-title">CO4 - Advanced Vector Search</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Sessions 19–24 | Vector Search and High-Dimensional Similarity</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Explore exact search, distance metrics, tree-based search, "
        "graph-based search and integrated vector search."
    )

    co4_sessions = {
        19: "Exact Vector Search",
        20: "Distance Metrics",
        21: "KD Tree and Ball Tree",
        22: "HNSW, NSG and DiskANN",
        23: "IVF, PQ, OPQ and Residual",
        24: "Integrated Vector Search"
    }

    for number, title in co4_sessions.items():

        with st.expander(f"Session {number} | {title}"):

            st.write(f"Topic: {title}")

            display_session_output(number)

# SESSION PROGRESS
# ==========================================

elif page == "Session Progress":

    st.markdown(
        '<div class="main-title">Project Session Progress</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Check your Python files, notes, viva and saved outputs.</div>',
        unsafe_allow_html=True
    )

    descriptions = {
    1: "Project Setup and Product Data",
    2: "Core Data Structures",
    3: "Product Search Operations",
    4: "Hashing and Collision Handling",
    5: "Profiling-Driven Optimization",
    6: "Performance Evaluation",
    7: "Fenwick Tree and Lazy Segment Tree",
    8: "Persistent Data Structures",
    9: "Suffix Array and LCP",
    10: "Suffix Automaton",
    11: "HLD and Link-Cut Tree Demonstrations",
    12: "Mo's Algorithm and Square-Root Decomposition",
    13: "Bloom Filter",
    14: "HyperLogLog",
    15: "Count-Min Sketch",
    16: "t-digest Latency Percentiles",
    17: "MinHash, LSH and SimHash",
    18: "Heavy Hitters and Approximation Review",
    19: "Exact Vector Search",
    20: "Distance Metrics",
    21: "KD Tree and Ball Tree",
    22: "HNSW, NSG and DiskANN",
    23: "IVF, PQ, OPQ and Residual",
    24: "Integrated Vector Search"
}

    completed = 0

    for number in range(1, 25):

        script = BASE_DIR / f"session{number}.py"
        notes = BASE_DIR / f"session{number}_notes.txt"
        viva = BASE_DIR / f"session{number}_viva.txt"
        output = RESULTS_DIR / f"session{number}_output.txt"

        script_exists = script.exists()
        notes_exists = notes.exists()
        viva_exists = viva.exists()
        output_exists = output.exists()

        if script_exists and output_exists:
            completed += 1
            status = "Completed"
        else:
            status = "Check Files"

        with st.expander(
            f"Session {number:02d} | {descriptions[number]} | {status}"
        ):

            col1, col2 = st.columns(2)

            with col1:
                st.write(
                    "Python file:",
                    "âœ… Available" if script_exists else "âŒ Missing"
                )
                st.write(
                    "Notes:",
                    "âœ… Available" if notes_exists else "Not found"
                )

            with col2:
                st.write(
                    "Viva:",
                    "âœ… Available" if viva_exists else "Not found"
                )
                st.write(
                    "Output:",
                    "âœ… Available" if output_exists else "âŒ Missing"
                )

            if output_exists:

                if st.button(
                    f"View Session {number} Output",
                    key=f"session_output_{number}"
                ):

                    st.code(
                        output.read_text(
                            encoding="utf-8",
                            errors="replace"
                        )
                    )

    st.divider()

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Completed Sessions", f"{completed}/24")

    with c2:
        percentage = completed / 24 * 100
        st.metric("Project Progress", f"{percentage:.1f}%")

    st.progress(completed / 24)

    if completed == 24:
        st.success("All 24 session programs and their outputs are present!")
    else:
        st.warning("Some session programs or outputs need checking.")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:15px; color:#718096;">
        <b>SMART MARKETPLACE</b><br>
        Search and Real-Time Analytics System<br>
        Probabilistic Data Structures and Vector Search | Sessions 1–24
    </div>
    """,
    unsafe_allow_html=True
)


