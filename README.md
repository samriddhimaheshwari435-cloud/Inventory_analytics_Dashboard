# Live Inventory Analytics Dashboard

An interactive inventory analytics dashboard built with **Python, MySQL, Pandas, NumPy, Plotly and Streamlit**. The application reads inventory records directly from a MySQL database and refreshes the dashboard every 30 seconds while the app session is active.

> **Project data:** This portfolio project uses synthetic sample data. It does not contain real company data or credentials.

## Dashboard screenshots

Add screenshots of your running dashboard to the `screenshots/` folder in this repository. The images will then appear here automatically on GitHub.

### 1. Dashboard overview
<P align ="Left">
  <img src ="Screenshots/Dashboard.png" alt="Dashboard Overview" width="850">
</P>

### 2. Inventory and stock analysis
<P align ="Left">
  <img src ="Screenshots/Dashboard2.png" alt="Inventory and stock analysis" width="850">
</P>

**How to add your screenshots:**
1. Run the dashboard locally and open it in your browser.
2. Capture clear screenshots of the overview, charts, product/category analysis and low-stock section. Use the Windows Snipping Tool (`Win + Shift + S`) if needed.
3. In your project folder, create a folder named `screenshots` (all lowercase).
4. Save the images using these exact names: `dashboard-overview.png`, `inventory-analysis.png`, `product-performance.png`, and `low-stock-alerts.png`.
5. In GitHub Desktop, commit and push the new `screenshots` folder and images. GitHub will render them in this section.

If your dashboard has fewer sections, you can use fewer screenshots: remove the unused image entries above and keep only the screenshots you actually add. Do not leave broken image links in the published README.

## Key features

- Direct data retrieval from a MySQL database.
- Automatic refresh every 30 seconds while the dashboard session is active.
- Inventory KPIs and stock-health monitoring.
- Product and category analysis.
- Low-stock alerts and reorder analysis.
- Interactive charts and filters using Plotly and Streamlit.
- Downloadable inventory or report data, where implemented in the app.

## Technology stack

- **Python** — application logic and data processing
- **MySQL** — relational database and inventory data source
- **Pandas / NumPy** — data manipulation and calculations
- **Plotly** — interactive visualisations
- **Streamlit** — dashboard interface

## Architecture

`MySQL inventory table` → `db.py connection/query layer` → `Pandas / NumPy` → `Streamlit + Plotly dashboard`

## Project structure

```text
inventory_analytics_mysql/
├── app.py
├── db.py
├── seed_database.py
├── schema.sql
├── requirements.txt
├── README.md
├── data/
│   └── inventory.csv
├── screenshots/
│   ├── Dashboard.png
│   ├── Dashboard2.png
└── .streamlit/
    └── secrets.toml.example
```

## Run the project locally

### 1. Install and start MySQL

1. Install MySQL Community Server and MySQL Workbench from [the official MySQL downloads page](https://dev.mysql.com/downloads/).
2. During setup, create and remember your MySQL password.
3. Open MySQL Workbench and connect to your local MySQL server.

### 2. Create the database and table

1. In MySQL Workbench, choose **File → Open SQL Script**.
2. Open this project's `schema.sql` file.
3. Click the lightning-bolt **Execute** button.
4. Confirm that the `inventory_analytics` database and `inventory` table were created.

The table contains the product, supplier, stock, sales and restock fields used by the dashboard.

### 3. Configure database credentials

1. Open the project folder in VS Code.
2. Open the `.streamlit` folder.
3. Copy `secrets.toml.example` and name the copy `secrets.toml`.
4. Enter your own MySQL credentials in `secrets.toml`. For example:

```toml
[mysql]
host = "127.0.0.1"
port = 3306
user = "root"
password = "YOUR_ACTUAL_MYSQL_PASSWORD"
database = "inventory_analytics"
```

**Never commit or upload `secrets.toml` to GitHub.** It contains private credentials and should be excluded through `.gitignore`.

### 4. Create a Python environment and install dependencies

Python 3.13 is recommended for this pinned package set on Windows. Open a VS Code terminal in the project folder and run:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install --only-binary=:all: -r requirements.txt
```

If PowerShell blocks environment activation, use a Command Prompt terminal and run:

```cmd
.venv\Scripts\activate.bat
```

### 5. Load the sample records into MySQL

With the virtual environment active, run:

```powershell
python seed_database.py
```

The script loads the bundled sample CSV records into MySQL. Running it again should update matching product IDs rather than create duplicate products, according to the seed script's implementation.

### 6. Start the dashboard

```powershell
python -m streamlit run app.py
```

Open the local URL printed in the terminal, normally `http://localhost:8501`.

## Test a database update

Keep the dashboard open. In MySQL Workbench, run an update against a product ID that exists in your sample table and has at least five units in stock:

```sql
UPDATE inventory
SET stock = stock - 5,
    units_sold = units_sold + 5,
    sales_revenue = sales_revenue + (5 * unit_cost)
WHERE product_id = 'SKU-0001';
```

Within the next refresh cycle (up to approximately 30 seconds), the dashboard should reflect the updated database values. If that product has fewer than five units, choose a smaller quantity or check its current stock first.

To inspect the table:

```sql
SELECT *
FROM inventory
ORDER BY product_name;
```

## Connecting a company's database in the future

The demo currently expects an `inventory` table with the columns queried by `db.py`. A company may have different table names, column names or a normalised database structure. With authorised read-only database access and a data dictionary, update the SQL query in `db.py` to map the company's data to the fields expected by the dashboard.

Keep database credentials in Streamlit Secrets or environment variables, never in source code. Do not expose a company's private database publicly. For a deployed Streamlit Cloud app, `127.0.0.1` refers to the cloud app container—not your laptop. A deployment therefore needs an appropriately secured, remotely reachable database or private network connection.

## Refresh behaviour and limitations

- The dashboard re-queries MySQL every 30 seconds while the app session is active.
- This is periodic polling (near-real-time refresh), not instant push-based change capture.
- Each refresh runs a database query. For larger production databases, use indexed queries, select only required columns and rows, and consider a reporting replica or API layer.
- The bundled sample data is synthetic and should not be represented as actual company data.

## Resume-ready project description

**Live Inventory Analytics Dashboard | Python, MySQL, Pandas, NumPy, Plotly, Streamlit**

- Built an interactive Streamlit dashboard connected to MySQL to retrieve and analyse inventory data directly from a relational database.
- Implemented periodic data refresh, inventory KPIs, category analysis and low-stock monitoring using Python, Pandas and NumPy.
- Created interactive Plotly visualisations to support stock-health tracking and inventory analysis.
