# 🏙️ UrbanPulse
### Urban Infrastructure Intelligence & Maintenance Priority Analytics
LINK: https://urbanpulse-elwv6fjm73njj4rnvqrnav.streamlit.app/

**Understand. Analyse. Prioritise.**

UrbanPulse is an interactive urban infrastructure intelligence dashboard built with Python, Streamlit, Pandas and Plotly. It analyses NYC 311 infrastructure service requests to explore infrastructure-related complaints, geographic patterns, service performance, data quality and maintenance review priorities.

The platform transforms raw service-request information into interactive visual insights to support data-driven urban infrastructure analysis.

---

## 📌 Project Overview

Urban infrastructure generates large volumes of service requests related to roads, traffic signals, water systems, streetlights, sewer systems and road signage.

UrbanPulse provides a centralised analytical platform to:

- Monitor infrastructure-related service requests.
- Explore geographic patterns across NYC boroughs.
- Analyse infrastructure demand by asset category.
- Evaluate request closure and resolution performance.
- Identify borough–asset combinations requiring maintenance review.
- Examine data quality and missing information.

**Project objective:** Build an interactive decision-support dashboard that makes urban infrastructure data easier to explore, interpret and prioritise.

## ✨ Key Features

- **Interactive City Dashboard:** Executive-level KPIs and infrastructure summaries.
- **Geospatial Intelligence:** Geographic visualisation of infrastructure requests.
- **Infrastructure Analytics:** Category-wise and borough-wise analysis.
- **Maintenance Priority Intelligence:** Weighted ranking of borough–asset combinations.
- **Service Performance Monitoring:** Closure rates and resolution-time analysis.
- **Request Explorer:** Detailed filtering and exploration of individual records.
- **Data Quality Audit:** Missing-value analysis, coordinate coverage and consistency checks.
- **CSV Export:** Download filtered analytical datasets.

## 🖥️ Dashboard Modules

UrbanPulse contains seven analytical modules.

| Module | Description |
|---|---|
| City Command | Executive overview of infrastructure requests and service indicators. |
| Geospatial Intelligence | Geographic distribution of reported infrastructure issues. |
| Infrastructure Analytics | Comparison of infrastructure categories and boroughs. |
| Maintenance Command | Ranked maintenance review priorities. |
| Service Performance | Request closure and resolution-time analysis. |
| Request Explorer | Detailed request-level data exploration. |
| Data Quality | Missing values, coordinate coverage and consistency checks. |

## 📊 Infrastructure Categories

The project analyses six infrastructure asset groups:

1. Roads & Pavements
2. Traffic Signals
3. Water Systems
4. Streetlights
5. Sewer Systems
6. Road Signage

## 🧠 Maintenance Priority Methodology

UrbanPulse uses a transparent weighted scoring framework to rank borough–asset combinations for maintenance review.

The priority framework considers three indicators:

| Indicator | Weight |
|---|---:|
| Request Volume | 40% |
| Open Request Share | 30% |
| Median Resolution Time | 30% |

**Priority Score Concept:**

Priority Score = (0.40 × Request Volume Component) + (0.30 × Open Share Component) + (0.30 × Resolution Time Component)

The components are combined using the project's normalised scoring methodology.

The dashboard displays three priority levels:

- **High:** Priority score ≥ 70
- **Medium:** Priority score ≥ 40
- **Monitor:** Priority score below 40

These scores are intended to support maintenance review and operational decision-making. They are not predictions of infrastructure failure.

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Python | Core programming and analytical logic |
| Pandas | Data cleaning, filtering and manipulation |
| Streamlit | Interactive dashboard development |
| Plotly Express | Interactive data visualisation |
| Plotly Graph Objects | Custom chart visualisation |
| HTML & CSS | Custom interface and visual design |
| Git & GitHub | Version control and project management |

## 📂 Project Structure

```text
UrbanPulse/
│
├── app.py
│
├── data/
│   └── processed/
│       └── infrastructure_requests.csv
│
├── outputs/
│   └── maintenance_priority_scores.csv
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

### Important Files

- `app.py` — Main Streamlit application containing dashboard logic, visualisations, filters and page navigation.
- `infrastructure_requests.csv` — Processed infrastructure service-request dataset.
- `maintenance_priority_scores.csv` — Borough and asset-group maintenance priority results.
- `requirements.txt` — Python dependencies.

## 📁 Dataset Information

**Data Source:** NYC Open Data – 311 Service Requests.

Dataset: [NYC 311 Service Requests](https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9)

The current project analysis uses January 2024 infrastructure-related service requests.

The processed project dataset contains approximately 23,166 records, as documented in the project build notes.

Relevant attributes include:

- Request ID
- Created Date
- Closed Date
- Borough
- Infrastructure Category
- Complaint Type
- Status
- Geographic Coordinates
- Resolution Information

The dashboard uses prepared CSV files rather than querying the source API live.

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/meenalsingh5925-creator/UrbanPulse.git
```

### 2. Navigate to the project folder

```bash
cd UrbanPulse
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The dashboard will open locally, usually at:

```text
http://localhost:8501
```

## 📈 Analytical Capabilities

UrbanPulse demonstrates practical applications of:

- Exploratory Data Analysis (EDA)
- Data Cleaning and Preprocessing
- Grouped Aggregation
- KPI Development
- Geospatial Data Visualisation
- Missing-Value Analysis
- Service Performance Analysis
- Weighted Multi-Criteria Scoring
- Interactive Dashboard Development

## ⚠️ Limitations

- The analysis is based on reported 311 service requests, not a complete physical infrastructure inventory.
- Request volumes can be influenced by population, reporting behaviour and service accessibility.
- Geographic analysis depends on the availability and quality of coordinates.
- Maintenance priority scores are relative indicators based on selected weights.
- The current application uses prepared historical data and is not a real-time monitoring system.
- The priority score does not establish the actual condition or probability of failure of an infrastructure asset.

## 🚀 Future Improvements

Potential future development includes:

- Multi-year infrastructure trend analysis.
- Predictive maintenance using validated machine learning models.
- Improved geographic clustering and hotspot detection.
- Automated data ingestion and refresh pipelines.
- More advanced infrastructure risk indicators.
- Integration with additional urban datasets.

These are planned enhancements, not claims about existing functionality.

## 👩‍💻 Author

**Meenal Singh**

IIT Madras – BS in Data Science and Applications

GitHub: [@meenalsingh5925-creator](https://github.com/meenalsingh5925-creator)

---

## 📄 License

This project is developed for educational, analytical and portfolio purposes.

---

**UrbanPulse — Turning Urban Data into Actionable Intelligence.**
