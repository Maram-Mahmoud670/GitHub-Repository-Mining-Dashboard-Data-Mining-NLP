from pathlib import Path
import ast

import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent


@st.cache_data
def list_csv_files():
    return sorted([p.name for p in ROOT.glob("*.csv")])


@st.cache_data
def load_csv(file_name: str) -> pd.DataFrame:
    return pd.read_csv(ROOT / file_name)


@st.cache_data
def get_row_count(file_name: str) -> int:
    try:
        return len(load_csv(file_name))
    except (FileNotFoundError, pd.errors.ParserError):
        return 0


def parse_list_text(value):
    if pd.isna(value):
        return []
    if isinstance(value, (list, tuple, set)):
        return list(value)
    text = str(value).strip()
    if not text:
        return []
    try:
        parsed = ast.literal_eval(text)
        if isinstance(parsed, (list, tuple, set)):
            return list(parsed)
    except (ValueError, SyntaxError):
        pass
    return [text]


def parse_frozenset_text(value):
    text = str(value)
    if text.startswith("frozenset"):
        text = text.replace("frozenset(", "").rstrip(")")
    return parse_list_text(text)


def pick_first_column(df: pd.DataFrame, candidates):
    for col in candidates:
        if col in df.columns:
            return col
    return None


def show_top_table(df: pd.DataFrame, score_col: str, label_col: str, top_n: int):
    subset = df[[label_col, score_col]].dropna()
    subset = subset.sort_values(score_col, ascending=False).head(top_n)
    st.dataframe(subset, width="stretch", height=360)
    chart_df = subset.set_index(label_col)
    st.bar_chart(chart_df[score_col], width="stretch", height=260)


def inject_styles():
    st.markdown(
        """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
  --ink: #f1f5f9;
  --muted: #94a3b8;
  --accent: #2dd4bf;
  --accent-2: #fbbf24;
  --card: rgba(30, 41, 59, 0.7);
  --stroke: rgba(255, 255, 255, 0.1);
  --bg-gradient: radial-gradient(1200px circle at 12% 8%, #0f172a 0%, #020617 45%, #0f172a 100%);
}

html, body, [class*="css"] {
  font-family: 'Space Grotesk', sans-serif;
  color: var(--ink);
}

h1, h2, h3, h4 {
  font-family: 'Fraunces', serif;
  letter-spacing: 0.2px;
}

.stApp {
  background: var(--bg-gradient);
}

/* Sidebar styling for dark mode */
[data-testid="stSidebar"] {
    background-color: #020617;
    border-right: 1px solid var(--stroke);
}

.block-container {
  padding-top: 5rem;
  padding-bottom: 4rem;
}

.hero {
  padding: 2.5rem 2.8rem;
  margin-top: 1rem;
  border-radius: 32px;
  background: linear-gradient(165deg, rgba(30, 41, 59, 0.7), rgba(15, 23, 42, 0.5));
  border: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
  position: relative;
  overflow: hidden;
  backdrop-filter: blur(16px);
}

.hero::after {
  content: "";
  position: absolute;
  top: -40px;
  right: -80px;
  width: 240px;
  height: 240px;
  background: radial-gradient(circle, rgba(45, 212, 191, 0.15), transparent 70%);
}

.hero-grid {
  display: grid;
  grid-template-columns: 1.2fr 0.8fr;
  gap: 1.5rem;
  align-items: center;
}

.kicker {
  text-transform: uppercase;
  letter-spacing: 0.25em;
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--accent);
}

.hero-title {
  font-size: 2.4rem;
  margin: 0.3rem 0 0.6rem;
  color: #ffffff;
}

.hero-subtitle {
  font-size: 1rem;
  color: var(--muted);
  line-height: 1.6;
}

.pill-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 0.9rem;
}

.pill {
  padding: 0.35rem 0.7rem;
  border-radius: 999px;
  background: rgba(45, 212, 191, 0.1);
  color: var(--accent);
  border: 1px solid rgba(45, 212, 191, 0.2);
  font-size: 0.74rem;
  font-weight: 600;
}

.stat-stack {
  display: grid;
  gap: 0.75rem;
}

.stat-card {
  padding: 0.9rem 1rem;
  border-radius: 16px;
  background: rgba(45, 212, 191, 0.05);
  border: 1px solid rgba(45, 212, 191, 0.2);
  backdrop-filter: blur(4px);
}

.stat-value {
  font-size: 1.6rem;
  font-weight: 700;
  color: var(--accent);
}

.stat-label {
  font-size: 0.85rem;
  color: var(--muted);
  margin-top: 0.1rem;
}

.section-title {
  margin-top: 2rem;
  font-size: 1.6rem;
  color: #ffffff;
}

.section-subtitle {
  color: var(--muted);
  margin-bottom: 0.8rem;
}

.metric-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 0.9rem;
}

.metric-card {
  padding: 0.95rem 1rem;
  border-radius: 16px;
  background: var(--card);
  border: 1px solid var(--stroke);
  box-shadow: 0 8px 18px rgba(0, 0, 0, 0.2);
  backdrop-filter: blur(12px);
}

.metric-label {
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  color: var(--muted);
}

.metric-value {
  font-size: 1.6rem;
  font-weight: 700;
  margin-top: 0.4rem;
  color: #ffffff;
}

.metric-sub {
  font-size: 0.85rem;
  color: var(--muted);
}

.spotlight-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 0.9rem;
}

.spotlight-card {
  padding: 1rem;
  border-radius: 18px;
  background: var(--card);
  border: 1px solid var(--stroke);
  backdrop-filter: blur(12px);
}

.spotlight-label {
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.18em;
  color: var(--accent-2);
  font-weight: 600;
}

.spotlight-name {
  font-size: 1.1rem;
  font-weight: 700;
  margin: 0.4rem 0 0.2rem;
  color: #ffffff;
}

.spotlight-meta {
  font-size: 0.85rem;
  color: var(--muted);
}

.spotlight-link {
  display: inline-block;
  margin-top: 0.4rem;
  font-size: 0.85rem;
  color: var(--accent);
  text-decoration: none;
  font-weight: 600;
}

.spotlight-link:hover {
  text-decoration: underline;
}

.callout {
  padding: 1rem 1.2rem;
  border-radius: 16px;
  background: rgba(251, 191, 36, 0.05);
  border: 1px solid rgba(251, 191, 36, 0.2);
  color: #fde68a;
}

.sidebar-note {
  padding: 0.6rem 0.8rem;
  border-radius: 12px;
  background: rgba(45, 212, 191, 0.1);
  color: var(--accent);
  font-size: 0.85rem;
  margin-top: 0.8rem;
  border: 1px solid rgba(45, 212, 191, 0.2);
}

/* Dataframe and other streamlit element overrides */
.stDataFrame, .stTable {
    background-color: transparent !important;
}

/* Fix for top bar integration */
header[data-testid="stHeader"] {
    background: rgba(2, 6, 23, 0.8) !important;
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--stroke);
}

/* Premium tab styling */
button[data-baseweb="tab"] {
    color: var(--muted) !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--accent) !important;
    border-bottom-color: var(--accent) !important;
}

/* Customize scrollbars */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}
::-webkit-scrollbar-track {
  background: rgba(15, 23, 42, 0.1);
}
::-webkit-scrollbar-thumb {
  background: rgba(148, 163, 184, 0.2);
  border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
  background: rgba(148, 163, 184, 0.3);
}
</style>
</style>
""",
        unsafe_allow_html=True,
    )


def render_metric_grid(metrics):
    if not metrics:
        return
    cards = "".join(
        [
            f"<div class='metric-card'><div class='metric-label'>{label}</div>"
            f"<div class='metric-value'>{value}</div><div class='metric-sub'>{detail}</div></div>"
            for label, value, detail in metrics
        ]
    )
    st.markdown(f"<div class='metric-grid'>{cards}</div>", unsafe_allow_html=True)


def render_hero(dataset_count: int, repo_count: int):
    stats_html = (
        "<div class='stat-stack'>"
        f"<div class='stat-card'><div class='stat-value'>{dataset_count:,}</div>"
        "<div class='stat-label'>Datasets loaded</div></div>"
        f"<div class='stat-card'><div class='stat-value'>{repo_count:,}</div>"
        "<div class='stat-label'>Repositories analyzed</div></div>"
        "</div>"
    )
    st.markdown(
        f"""
<div class="hero">
  <div class="hero-grid">
    <div>
      <div class="kicker">GitHub Repository Mining</div>
      <div class="hero-title">Mapping open-source technology stacks</div>
      <div class="hero-subtitle">
        Explore how repositories connect through shared technologies, PageRank influence, and
        association rules. This dashboard blends web mining, link analysis, and BERT-driven
        categorization into one narrative.
      </div>
      <div class="pill-row">
        <span class="pill">PageRank + HITS</span>
        <span class="pill">Apriori / FP-Growth</span>
        <span class="pill">BERT classification</span>
      </div>
    </div>
    {stats_html}
  </div>
</div>
""",
        unsafe_allow_html=True,
    )


def extract_spotlight(df: pd.DataFrame, label_col, score_col, title, url_col="URL"):
    if not label_col or not score_col or df.empty:
        return None
    columns = [label_col, score_col]
    if url_col in df.columns:
        columns.append(url_col)
    subset = df[columns].dropna()
    if subset.empty:
        return None
    row = subset.sort_values(score_col, ascending=False).iloc[0]
    return {
        "title": title,
        "name": str(row[label_col]),
        "score": float(row[score_col]),
        "url": str(row[url_col]) if url_col in subset.columns else "",
    }


def render_spotlights(spotlights):
    spotlights = [s for s in spotlights if s]
    if not spotlights:
        return
    cards = ""
    for item in spotlights:
        link_html = (
            f"<a class='spotlight-link' href='{item['url']}' target='_blank'>Open repo</a>"
            if item.get("url")
            else ""
        )
        cards += (
            "<div class='spotlight-card'>"
            f"<div class='spotlight-label'>{item['title']}</div>"
            f"<div class='spotlight-name'>{item['name']}</div>"
            f"<div class='spotlight-meta'>Score: {item['score']:.4f}</div>"
            f"{link_html}"
            "</div>"
        )
    st.markdown(f"<div class='spotlight-grid'>{cards}</div>", unsafe_allow_html=True)


def render_section_header(title, subtitle):
    st.markdown(f"<div class='section-title'>{title}</div>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(
            f"<div class='section-subtitle'>{subtitle}</div>",
            unsafe_allow_html=True,
        )


st.set_page_config(page_title="GitHub Repository Mining", layout="wide")
inject_styles()

csv_files = list_csv_files()
repo_count = get_row_count("bert_data.csv") if "bert_data.csv" in csv_files else 0
render_hero(len(csv_files), repo_count)

if not csv_files:
    st.warning("No CSV files found in the workspace root.")
    st.stop()

st.sidebar.header("Navigate")
section = st.sidebar.radio(
    "Explore",
    [
        "Overview",
        "Dataset Explorer",
        "Graph and Pattern Analysis",
        "BERT Analysis",
        "About",
    ],
)

top_n = st.sidebar.slider("Top N", min_value=5, max_value=50, value=15)
st.sidebar.markdown(
    f"<div class='sidebar-note'>Datasets detected: {len(csv_files)}</div>",
    unsafe_allow_html=True,
)

if section == "Overview":
    render_section_header(
        "Signal overview",
        "Key counts and fastest entry points into the analysis.",
    )

    metrics = []
    if "bert_data.csv" in csv_files:
        metrics.append(("Repositories", f"{get_row_count('bert_data.csv'):,}", "BERT metadata"))
    rules_count = 0
    if "rules.csv" in csv_files:
        rules_count = get_row_count("rules.csv")
    elif "association_rules.csv" in csv_files:
        rules_count = get_row_count("association_rules.csv")
    if rules_count:
        metrics.append(("Association rules", f"{rules_count:,}", "Lift + confidence"))
    if "itemsets.csv" in csv_files:
        metrics.append(("Itemsets", f"{get_row_count('itemsets.csv'):,}", "Apriori / FP-Growth"))
    if "classification_results.csv" in csv_files:
        metrics.append(
            (
                "Classifications",
                f"{get_row_count('classification_results.csv'):,}",
                "BERT categories",
            )
        )
    render_metric_grid(metrics)

    render_section_header(
        "Repository spotlights",
        "The most influential repositories across multiple signals.",
    )

    spotlights = []
    if "pagerank_results.csv" in csv_files:
        pr_df = load_csv("pagerank_results.csv")
        spotlights.append(
            extract_spotlight(
                pr_df,
                pick_first_column(pr_df, ["Name", "URL"]),
                pick_first_column(pr_df, ["PageRank_Score", "pagerank_score"]),
                "Top PageRank",
            )
        )
    if "pagerank.csv" in csv_files and len(spotlights) == 0:
        pr_df = load_csv("pagerank.csv")
        spotlights.append(
            extract_spotlight(
                pr_df,
                pick_first_column(pr_df, ["Name", "URL"]),
                pick_first_column(pr_df, ["PageRank_Score", "pagerank_score"]),
                "Top PageRank",
            )
        )
    if "hubs.csv" in csv_files:
        hubs_df = load_csv("hubs.csv")
        spotlights.append(
            extract_spotlight(
                hubs_df,
                pick_first_column(hubs_df, ["Name", "URL"]),
                pick_first_column(hubs_df, ["Hub_Score", "hub_score"]),
                "Top Hub",
            )
        )
    if "authorities.csv" in csv_files:
        auth_df = load_csv("authorities.csv")
        spotlights.append(
            extract_spotlight(
                auth_df,
                pick_first_column(auth_df, ["Name", "URL"]),
                pick_first_column(auth_df, ["Authority_Score", "authority_score"]),
                "Top Authority",
            )
        )
    if "rules.csv" in csv_files or "association_rules.csv" in csv_files:
        rules_file = "rules.csv" if "rules.csv" in csv_files else "association_rules.csv"
        rules_df = load_csv(rules_file)
        if "lift" in rules_df.columns:
            rules_df = rules_df.dropna(subset=["lift"])
            if not rules_df.empty:
                row = rules_df.sort_values("lift", ascending=False).iloc[0]
                spotlights.append(
                    {
                        "title": "Top Rule",
                        "name": f"{row['antecedents']} -> {row['consequents']}",
                        "score": float(row["lift"]),
                        "url": "",
                    }
                )
    render_spotlights(spotlights)

    render_section_header(
        "Dataset shelf",
        "Jump into any dataset and scan the first rows.",
    )
    preview_file = st.selectbox("Preview dataset", csv_files)
    st.dataframe(load_csv(preview_file).head(25), width="stretch", height=320)

elif section == "Dataset Explorer":
    render_section_header(
        "Dataset explorer",
        "Slice, filter, and profile a dataset before modeling.",
    )
    selected_file = st.selectbox("Select a dataset", csv_files)
    df = load_csv(selected_file)
    st.write(f"Rows: {len(df):,}  Columns: {len(df.columns)}")

    with st.expander("Quick filter"):
        filter_column = st.selectbox("Column", ["(none)"] + list(df.columns))
        query_text = st.text_input("Contains")
        if filter_column != "(none)" and query_text:
            df = df[df[filter_column].astype(str).str.contains(query_text, case=False, na=False)]
            st.write(f"Filtered rows: {len(df):,}")

    st.dataframe(df.head(200), width="stretch", height=420)

    if st.checkbox("Show numeric summary"):
        numeric = df.select_dtypes(include=[np.number])
        if numeric.empty:
            st.info("No numeric columns found.")
        else:
            st.dataframe(numeric.describe().T, width="stretch")

elif section == "Graph and Pattern Analysis":
    render_section_header(
        "Graph and pattern analysis",
        "PageRank influence, HITS leadership, and association rules in one place.",
    )

    pr_tab, hits_tab, pattern_tab = st.tabs(["PageRank", "HITS", "Patterns"])

    with pr_tab:
        pagerank_file = None
        for candidate in ["pagerank_results.csv", "pagerank.csv", "pagerank_light.csv"]:
            if candidate in csv_files:
                pagerank_file = candidate
                break

        if pagerank_file:
            pr_df = load_csv(pagerank_file)
            label_col = pick_first_column(pr_df, ["Name", "URL"])
            score_col = pick_first_column(pr_df, ["PageRank_Score", "pagerank_score"])

            if "Language_Grouped" in pr_df.columns:
                languages = ["All"] + sorted(pr_df["Language_Grouped"].dropna().unique().tolist())
                selected_lang = st.selectbox("Language", languages)
                if selected_lang != "All":
                    pr_df = pr_df[pr_df["Language_Grouped"] == selected_lang]

            if label_col and score_col:
                col1, col2 = st.columns([1.4, 1])
                with col1:
                    show_top_table(pr_df, score_col, label_col, top_n)
                with col2:
                    st.markdown("**Rank vs Stars**")
                    if "Stars" in pr_df.columns:
                        scatter_df = pr_df[["Stars", score_col]].dropna()
                        scatter_df = scatter_df.rename(columns={score_col: "PageRank"})
                        st.scatter_chart(scatter_df, x="Stars", y="PageRank", width="stretch", height=260)
                    else:
                        st.info("Stars column not found for scatter plot.")
            else:
                st.info("PageRank dataset is missing expected columns.")
        else:
            st.info("No PageRank dataset found.")

    with hits_tab:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Top hubs**")
            if "hubs.csv" in csv_files:
                hubs_df = load_csv("hubs.csv")
                label_col = pick_first_column(hubs_df, ["Name", "URL"])
                score_col = pick_first_column(hubs_df, ["Hub_Score", "hub_score"])
                if label_col and score_col:
                    show_top_table(hubs_df, score_col, label_col, top_n)
                else:
                    st.info("Hubs dataset is missing expected columns.")
            else:
                st.info("No hubs dataset found.")

        with col2:
            st.markdown("**Top authorities**")
            if "authorities.csv" in csv_files:
                auth_df = load_csv("authorities.csv")
                label_col = pick_first_column(auth_df, ["Name", "URL"])
                score_col = pick_first_column(auth_df, ["Authority_Score", "authority_score"])
                if label_col and score_col:
                    show_top_table(auth_df, score_col, label_col, top_n)
                else:
                    st.info("Authorities dataset is missing expected columns.")
            else:
                st.info("No authorities dataset found.")

    with pattern_tab:
        st.markdown("**Frequent itemsets**")
        if "itemsets.csv" in csv_files:
            itemsets_df = load_csv("itemsets.csv")
            if "itemsets" in itemsets_df.columns and "support" in itemsets_df.columns:
                support_min = float(itemsets_df["support"].min())
                support_max = float(itemsets_df["support"].max())
                min_support = st.slider(
                    "Minimum support",
                    min_value=round(support_min, 4),
                    max_value=round(support_max, 4),
                    value=round(max(support_min, support_max * 0.5), 4),
                )
                display_df = itemsets_df[itemsets_df["support"] >= min_support].copy()
                display_df["itemsets"] = display_df["itemsets"].apply(parse_frozenset_text).apply(
                    lambda items: ", ".join(items)
                )
                display_df = display_df.sort_values("support", ascending=False).head(top_n)
                st.dataframe(display_df, width="stretch", height=360)
                st.bar_chart(display_df.set_index("itemsets")["support"], width="stretch", height=260)
            else:
                st.info("Itemsets dataset is missing expected columns.")
        else:
            st.info("No itemsets dataset found.")

        st.markdown("**Association rules**")
        rules_file = None
        for candidate in ["rules.csv", "association_rules.csv"]:
            if candidate in csv_files:
                rules_file = candidate
                break

        if rules_file:
            rules_df = load_csv(rules_file)
            required = {"antecedents", "consequents", "support", "confidence", "lift"}
            if required.issubset(set(rules_df.columns)):
                lift_min = float(rules_df["lift"].min())
                lift_max = float(rules_df["lift"].max())
                min_lift = st.slider(
                    "Minimum lift",
                    min_value=round(lift_min, 2),
                    max_value=round(lift_max, 2),
                    value=round(max(lift_min, lift_max * 0.5), 2),
                )
                display_df = rules_df[rules_df["lift"] >= min_lift].copy()
                display_df["antecedents"] = display_df["antecedents"].apply(parse_frozenset_text).apply(
                    lambda items: ", ".join(items)
                )
                display_df["consequents"] = display_df["consequents"].apply(parse_frozenset_text).apply(
                    lambda items: ", ".join(items)
                )
                display_df = display_df.sort_values("lift", ascending=False).head(top_n)
                st.dataframe(
                    display_df[["antecedents", "consequents", "support", "confidence", "lift"]],
                    width="stretch",
                    height=360,
                )
                st.bar_chart(display_df.set_index("antecedents")["lift"], width="stretch", height=260)
            else:
                st.info("Rules dataset is missing expected columns.")
        else:
            st.info("No rules dataset found.")

elif section == "BERT Analysis":
    render_section_header(
        "BERT analysis",
        "Classification results plus repository metadata trends.",
    )

    cls_tab, meta_tab, infer_tab = st.tabs(["Classification", "Metadata", "Inference (stub)"])

    with cls_tab:
        if "classification_results.csv" in csv_files:
            cls_df = load_csv("classification_results.csv")
            st.dataframe(cls_df.head(100), width="stretch", height=360)
            if "Category" in cls_df.columns:
                counts = cls_df["Category"].value_counts().head(top_n)
                st.bar_chart(counts, width="stretch", height=260)
        else:
            st.info("No classification results dataset found.")

    with meta_tab:
        if "bert_data.csv" in csv_files:
            bert_df = load_csv("bert_data.csv")
            search_name = st.text_input("Search repository name")
            if search_name and "Name" in bert_df.columns:
                bert_df = bert_df[bert_df["Name"].astype(str).str.contains(search_name, case=False, na=False)]
            st.dataframe(bert_df.head(50), width="stretch", height=360)

            if "Language" in bert_df.columns:
                lang_counts = bert_df["Language"].value_counts().head(top_n)
                st.bar_chart(lang_counts, width="stretch", height=260)

            topic_col = pick_first_column(
                bert_df,
                ["Topics", "Clean_Topics", "Cleaned_Stack", "Tech_Stack"],
            )
            if topic_col:
                topics = bert_df[topic_col].apply(parse_list_text).explode()
                topics = topics.dropna().astype(str)
                topic_counts = topics.value_counts().head(top_n)
                st.markdown("**Top topics**")
                st.bar_chart(topic_counts, width="stretch", height=260)
        else:
            st.info("No BERT metadata dataset found.")

    with infer_tab:
        st.markdown(
            "<div class='callout'>"
            "This section can run a transformer model on repository descriptions. "
            "Add model loading and inference once dependencies are approved."
            "</div>",
            unsafe_allow_html=True,
        )

else:
    render_section_header("About", "What this dashboard delivers in the project storyline.")
    st.write("Streamlit GUI for the Data Mining project.")
    st.write("Edit app.py to add new analyses or visualizations.")
    st.write("Datasets found in workspace root:")
    st.write(", ".join(csv_files))
