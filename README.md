# 📦 Live Inventory Analytics Dashboard

<p align="center">
  <b>Real-time inventory insights powered by Python, MySQL & Streamlit</b><br>
  Monitor stock levels, explore product performance, and identify low-stock items through an interactive analytics dashboard.
</p>

---

## 👀 Dashboard Preview

<<<<<<< HEAD
Explore the dashboard interface through the screenshots below.

### 📊 Dashboard Overview
![Dashboard overview](screenshots/Dashboard.png)

### 📈 Inventory & Stock Analysis
![Inventory and stock analysis](screenshots/Dashboard2.png)

> 💡 **Screenshot tip:** Keep these image files inside the `screenshots/` folder. Their filenames must match the links above. If you rename the images, update the paths in this README too.

Add screenshots of your running dashboard to the `screenshots/` folder in this repository. The images will then appear here automatically on GitHub.

### 1. Dashboard overview
<P align ="Left">
  <img src ="Screenshots/Dashboard.png" alt="Dashboard Overview" width="850">
</P>

### 2. Inventory and stock analysis
<P align ="Left">
  <img src ="Screenshots/Dashboard2.png" alt="Inventory and stock analysis" width="850">
</P>
>>>>>>> c183945931746f4500610ab5fd432ac144281ecb

---

## ✨ Key Features

- 🗄️ **MySQL database connection** — retrieves inventory records directly from a relational database.
- 🔄 **Automatic refresh** — refreshes dashboard data every 30 seconds while the app session is active.
- 📦 **Inventory monitoring** — tracks stock levels and overall stock health.
- 🚨 **Low-stock alerts** — helps identify products that may need restocking.
- 🛍️ **Product & category analysis** — explores inventory performance across products and categories.
- 📊 **Interactive visualisations** — displays insights through Plotly charts and Streamlit components.
- 🔎 **Data exploration** — supports interactive filters for analysing inventory information.

> 🧪 **Sample data notice:** This portfolio project uses synthetic sample data. It does not contain real company data or credentials.

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| 🐍 **Python** | Application logic and data processing |
| 🐬 **MySQL** | Relational database and inventory data source |
| 🐼 **Pandas** | Data manipulation and analysis |
| 🔢 **NumPy** | Numerical calculations |
| 📊 **Plotly** | Interactive charts and visualisations |
| ⚡ **Streamlit** | Interactive dashboard interface |

## 🔄 How It Works

```text
MySQL Inventory Table
        ↓
db.py — Database Connection & Queries
        ↓
Pandas / NumPy — Data Processing
        ↓
Plotly + Streamlit — Interactive Dashboard
        ↓
Automatic Refresh Every 30 Seconds
```

## 📁 Project Structure

```text
inventory_analytics_mysql/
│
├── 📄 app.py
├── 📄 db.py
├── 📄 seed_database.py
├── 📄 schema.sql
├── 📄 requirements.txt
├── 📄 README.md
│
├── 📂 data/
│   └── inventory.csv
│
├── 📂 screenshots/
│   ├── Dashboard.png
│   └── Dashboard2.png
│
└── 📂 .streamlit/
    └── secrets.toml.example
```

---

## 🚀 Getting Started

Follow these steps to run the dashboard locally.

### 1️⃣ Install MySQL

1. Install **MySQL Community Server** and **MySQL Workbench** from the [official MySQL downloads page](https://dev.mysql.com/downloads/).
2. During setup, create and remember your MySQL password.
3. Open MySQL Workbench and connect to your local MySQL server.

### 2️⃣ Create the Database

1. In MySQL Workbench, select **File → Open SQL Script**.
2. Open the project's `schema.sql` file.
3. Click the ⚡ **Execute** button.
4. Confirm that the `inventory_analytics` database and `inventory` table have been created.

The table contains the product, supplier, stock, sales and restock fields used by the dashboard.

### 3️⃣ Configure Database Credentials

1. Open the project folder in VS Code.
2. Open the `.streamlit` folder.
3. Copy `secrets.toml.example` and rename the copy to `secrets.toml`.
4. Add your own MySQL credentials:

```toml
[mysql]
host = "127.0.0.1"
port = 3306
user = "root"
password = "YOUR_ACTUAL_MYSQL_PASSWORD"
database = "inventory_analytics"
```

🔐 **Security reminder:** Never commit or upload `secrets.toml` to GitHub. It contains private credentials and should be excluded through `.gitignore`.

### 4️⃣ Set Up Python & Install Dependencies

Python 3.13 is recommended for this pinned package set on Windows.

Open a VS Code terminal in the project folder and run:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install --only-binary=:all: -r requirements.txt
```

If PowerShell blocks environment activation, use a Command Prompt terminal:

```cmd
.venv\Scripts\activate.bat
```

### 5️⃣ Load the Sample Data

With the virtual environment activated, run:

```powershell
python seed_database.py
```

This script loads the bundled sample CSV records into MySQL. Running it again should update matching product IDs rather than create duplicate products, according to the seed script's implementation.

### 6️⃣ Launch the Dashboard

Run:

```powershell
python -m streamlit run app.py
```

Open the local URL shown in your terminal, usually:

```text
http://localhost:8501
```

🎉 Your inventory analytics dashboard should now be running!

---

## 🧪 Test the Database Updates

Keep the dashboard open. In MySQL Workbench, run an update against a product ID that exists in your sample table and has at least five units in stock:

```sql
UPDATE inventory
SET stock = stock - 5,
    units_sold = units_sold + 5,
    sales_revenue = sales_revenue + (5 * unit_cost)
WHERE product_id = 'SKU-0001';
```

Within the next refresh cycle (up to approximately 30 seconds), the dashboard should reflect the updated database values. If that product has fewer than five units, choose a smaller quantity or check its current stock first.

To inspect the inventory table:

```sql
SELECT *
FROM inventory
ORDER BY product_name;
```

---

## 🏢 Connecting a Company's Database in the Future

The demo currently expects an `inventory` table with the columns queried by `db.py`.

A company may use different table names, column names or a normalised database structure. With authorised read-only database access and a data dictionary, update the SQL query in `db.py` to map the company's data to the fields expected by the dashboard.

- 🔐 Keep credentials in Streamlit Secrets or environment variables, never directly in source code.
- 🛡️ Do not expose a company's private database publicly.
- ☁️ For a deployed Streamlit Cloud app, `127.0.0.1` refers to the cloud app container—not your laptop. Deployment therefore requires an appropriately secured, remotely reachable database or private network connection.

## ⚙️ Refresh Behaviour & Limitations

- 🔄 The dashboard re-queries MySQL every 30 seconds while the app session is active.
- ⏱️ This is periodic polling (near-real-time refresh), not instant push-based change capture.
- 📚 Each refresh runs a database query. For larger production databases, use indexed queries, select only the required columns and rows, and consider a reporting replica or API layer.
- 🧪 The bundled sample data is synthetic and should not be represented as actual company data.

---

## 💼 Resume-Ready Project Description

**Live Inventory Analytics Dashboard | Python, MySQL, Pandas, NumPy, Plotly, Streamlit**

- Built an interactive Streamlit dashboard connected to MySQL to retrieve and analyse inventory data directly from a relational database.
- Implemented periodic data refresh, inventory KPIs, category analysis and low-stock monitoring using Python, Pandas and NumPy.
- Created interactive Plotly visualisations to support stock-health tracking and inventory analysis.

---

<p align="center">
  ⭐ <b>If you find this project interesting, feel free to explore the repository!</b><br>
  Made with 🐍 Python | 🐬 MySQL | ⚡ Streamlit
</p>
