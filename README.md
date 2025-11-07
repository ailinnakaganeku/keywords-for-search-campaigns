# SEM Keyword Generator

This project contains a simple Python script to automatically generate a list of exact-match keywords for an SEM (Search Engine Marketing) campaign.

Based on a predefined list of products (e.g., 'sofas', 'recliners') and a list of commercial keywords (e.g., 'buy', 'price'), it generates combinations in both directions (`product + word` and `word + product`) and formats them into a CSV file ready for upload.

---

## Setup & Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/ailinnakaganeku/keywords-for-search-campaigns.git](https://github.com/ailinnakaganeku/keywords-for-search-campaigns.git)
    cd keywords-for-search-campaigns
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```
    *(On Windows, use: `.\.venv\Scripts\activate`)*

3.  **Install dependencies:**
    *(Uses the system-safe pip module)*
    ```bash
    python3 -m pip install -r requirements.txt
    ```

---

## How to Run

With the virtual environment activated, run the main script:

```bash
python3 main.py