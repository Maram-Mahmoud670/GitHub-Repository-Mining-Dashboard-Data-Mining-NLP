# GitHub Repository Mining Dashboard

A comprehensive data mining project designed to map and analyze open-source technology stacks. This project leverages graph theory, association rule mining, and natural language processing to uncover patterns in how software repositories evolve and connect.

![Dashboard Preview](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python)

## 🚀 Overview

This dashboard blends multiple data mining signals into one cohesive narrative:
- **Link Analysis**: Identifying influential repositories using PageRank and HITS (Hubs and Authorities).
- **Market Basket Analysis**: Using Apriori and FP-Growth algorithms to find frequent technology patterns and association rules.
- **NLP & Classification**: Utilizing BERT-based embeddings and classification to categorize repositories based on their descriptions.

## ✨ Key Features

- **Signal Overview**: High-level metrics showing the scale of analysis (repositories, rules, classifications).
- **Repository Spotlights**: Dynamic ranking of the "most important" repos across different signals.
- **Dataset Explorer**: Profiling and filtering tools for raw repository metadata.
- **Graph & Pattern Analysis**:
    - **PageRank**: Identifying global influence.
    - **HITS**: Distinguishing between technology "Hubs" and "Authorities".
    - **Association Rules**: Discovering which technologies are frequently used together (e.g., `react` -> `typescript`).
- **BERT Analysis**: Deep dives into repository categories and metadata trends using transformer models.

## 🛠️ Technology Stack

- **Frontend**: [Streamlit](https://streamlit.io/) (with custom premium dark-technical CSS)
- **Data Processing**: [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Graph Mining**: [NetworkX](https://networkx.org/)
- **Pattern Mining**: [MLxtend](http://rasbt.github.io/mlxtend/)
- **NLP/ML**: [HuggingFace Transformers (BERT)](https://huggingface.co/docs/transformers/index), [Scikit-learn](https://scikit-learn.org/)

## 📁 Project Structure

```text
├── .streamlit/
│   └── config.toml         # Streamlit theme configuration (Dark Mode)
├── MiningGithub.ipynb     # Core data mining pipeline (Cleaning, Graphing, ML)
├── app.py                 # Interactive Streamlit dashboard
├── requirements.txt       # Project dependencies
└── *.csv                  # Processed datasets (PageRank, Rules, BERT results)
```

## ⚙️ Installation & Usage

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd "Data Mining Project"
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Dashboard**:
   ```bash
   streamlit run app.py
   ```

## 📊 Data Source

The project uses the [GitHub Repositories Dataset](https://www.kaggle.com/datasets/donbarbos/github-repos) containing metadata for over 200,000 repositories, including stars, forks, languages, and topics.

---
*Developed as part of the Data Mining Course (Semester 6).*
