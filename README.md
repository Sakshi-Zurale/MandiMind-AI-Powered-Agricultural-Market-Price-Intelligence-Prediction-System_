 <div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:14532D,50:16A34A,100:84CC16&height=220&section=header&text=MandiMind&fontSize=65&fontColor=ffffff&fontAlignY=38&desc=AI-Powered%20Agricultural%20Market%20Intelligence&descSize=17&descAlignY=58&animation=fadeIn" width="100%" />

<img src="https://readme-typing-svg.demolab.com?font=Montserrat&weight=600&size=20&duration=3000&pause=900&color=16A34A&center=true&vCenter=true&width=750&lines=Empowering+Farmers+with+Intelligent+Insights+%F0%9F%8C%B1;Explore+Markets.+Analyse+Trends.+Predict+Prices.+%F0%9F%93%88;Technology+for+a+Smarter+Agricultural+Future+%F0%9F%9A%9C" alt="Animated introduction" />

<p>
  <b>🌱 Turning Agricultural Data into Smarter Decisions</b>
</p>

<p>
  <img src="https://img.shields.io/badge/Domain-AgriTech-228B22?style=for-the-badge&logo=leaflet&logoColor=white" />
  <img src="https://img.shields.io/badge/AI-Machine%20Learning-14532D?style=for-the-badge&logo=googlecolab&logoColor=white" />
  <img src="https://img.shields.io/badge/Platform-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Completed-16A34A?style=for-the-badge&logo=checkmarx&logoColor=white" />
</p>

<p>
  <a href="#-overview">Overview</a> •
  <a href="#-features">Features</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-technology-stack">Tech Stack</a> •
  <a href="#-installation">Installation</a>
</p>

</div>

---

## 🌾 01 | Project Overview

<table>
<tr>
<td width="58%" valign="top">

### What is MandiMind?

**MandiMind** is an AI-powered agricultural market price intelligence and prediction platform developed to help farmers make informed decisions about where and when to sell their agricultural produce.

Agricultural markets are dynamic. Commodity prices fluctuate across states, districts, and mandis. Accessing, comparing, and understanding this information can be difficult for farmers.

MandiMind brings market price discovery, interactive analytics, machine learning-based forecasting, and AI-powered assistance together in one farmer-friendly platform.

**Our mission:** Bridge the gap between agricultural market data and intelligent farmer decision-making.

</td>
<td width="42%" align="center" valign="middle">

<img src="https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=700&auto=format&fit=crop&q=85" width="100%" alt="Green agricultural fields" />

<br/>

<b>🌱 Smart Agriculture. Smarter Markets.</b>

</td>
</tr>
</table>

### 🎯 Our Objectives

- 🌱 Make agricultural market information accessible.
- 💹 Help farmers explore and compare mandi prices.
- 📊 Convert historical records into meaningful insights.
- 🔮 Explore future price estimates using machine learning.
- 🤖 Simplify market information through an AI assistant.
- 🚜 Support informed, data-driven selling decisions.

---

## ✨ 02 | Platform Features

<table>
<tr>
<td width="50%" valign="top">

### 👨‍🌾 Farmer Profile
- Farmer registration and login.
- Personalised farmer profile.
- User-specific access to platform features.

</td>
<td width="50%" valign="top">

### 💹 Price Intelligence
- Search by crop and location.
- Minimum, maximum and modal prices.
- Reporting date and market details.
- Compare available mandis.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📈 Market Trends
- Interactive price charts.
- Historical market analysis.
- Commodity-wise insights.
- Market comparison and trends.

</td>
<td width="50%" valign="top">

### 🔮 Price Forecasting
- Machine learning-based estimates.
- 3-day and 7-day horizons.
- 30-day and 60-day horizons.
- Model evaluation and forecast analysis.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🤖 AI Agricultural Assistant
- Conversational market queries.
- Explanations of available price information.
- Market trend interpretation.
- Optional Gemini API integration.

</td>
<td width="50%" valign="top">

### 🏪 Mandi Finder
- Explore available mandi information.
- Discover supported markets.
- Location-based market exploration where data is available.

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### 🩺 Data & Model Health
- Imported record statistics.
- Dataset coverage information.
- Data quality monitoring.
- Latest reporting date and model availability.

</td>
</tr>
</table>

---

## 🖼️ 03 | Application Preview

<div align="center">

### Experience the MandiMind Interface

</div>

> 📸 **Add your actual application screenshots** to the `screenshots/` folder using the filenames below. These sections are ready for your real project images.

<table>
<tr>
<td width="50%" align="center">

**🏡 Farmer Dashboard**

<img src="screenshots/dashboard.png" width="100%" alt="MandiMind Dashboard screenshot" />

</td>
<td width="50%" align="center">

**💹 Price Intelligence**

<img src="screenshots/price-intelligence.png" width="100%" alt="Price Intelligence screenshot" />

</td>
</tr>
<tr>
<td width="50%" align="center">

**📈 Market Trends**

<img src="screenshots/market-trends.png" width="100%" alt="Market Trends screenshot" />

</td>
<td width="50%" align="center">

**🔮 Price Forecast**

<img src="screenshots/price-forecast.png" width="100%" alt="Price Forecast screenshot" />

</td>
</tr>
<tr>
<td width="50%" align="center">

**🤖 AI Assistant**

<img src="screenshots/ai-assistant.png" width="100%" alt="AI Assistant screenshot" />

</td>
<td width="50%" align="center">

**🩺 Data Model Health**

<img src="screenshots/data-health.png" width="100%" alt="Data Model Health screenshot" />

</td>
</tr>
</table>

---

## 🏗️ 04 | System Architecture

<div align="center">

```mermaid
flowchart TD
    A["🌾 Government Mandi Price Dataset"] --> B["📂 CSV Data Collection"]
    B --> C["🧹 Data Cleaning & Validation"]
    C --> D["🗄️ SQLite Database"]

    D --> E["💹 Price Intelligence"]
    D --> F["📈 Market Trends"]
    D --> G["🔮 ML Forecasting"]
    D --> H["🏪 Mandi Finder"]

    E --> I["👨‍🌾 Farmer Dashboard"]
    F --> I
    G --> I
    H --> I

    D --> J["🤖 AI Assistant"]
    J --> I

    I --> K["🌱 Smarter Selling Decisions"]

    style A fill:#dcfce7,stroke:#15803d,color:#14532d
    style D fill:#bbf7d0,stroke:#15803d,color:#14532d
    style I fill:#166534,stroke:#14532d,color:#ffffff
    style K fill:#14532d,stroke:#14532d,color:#ffffff
```

</div>

### 🔄 How the System Works

| Step | Stage | What Happens |
|:---:|---|---|
| 01 | 📥 Data Collection | Import available government mandi price datasets. |
| 02 | 🧹 Preprocessing | Validate, clean and standardise records. |
| 03 | 🗄️ Database | Store processed data in SQLite. |
| 04 | 🔍 Retrieval | Retrieve prices based on crop and location. |
| 05 | 📊 Analytics | Analyse and visualise market information. |
| 06 | 🧠 ML Processing | Prepare historical features and train forecasting models. |
| 07 | 🤖 AI Integration | Explain available market insights conversationally. |
| 08 | 🚜 Farmer Interface | Present information through an interactive dashboard. |

---

## 🛠️ 05 | Technology Stack

<div align="center">

### Built with these technologies

<img src="https://skillicons.dev/icons?i=python,sqlite,html,css&theme=light" alt="Core technology icons" />

<br/>

<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
<img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
<img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" />
<img src="https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" />
<img src="https://img.shields.io/badge/Gemini_API-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white" />

</div>

| Technology | Application in MandiMind |
|---|---|
| Python | Core application logic |
| Streamlit | Web application and dashboard |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical computations |
| SQLite | Structured data storage |
| Scikit-learn | Machine learning and forecasting |
| Plotly | Interactive data visualisation |
| Gemini API | Optional AI assistant integration |
| HTML & CSS | Custom interface styling |

---

## 🧠 06 | Machine Learning & Forecasting

MandiMind uses historical market price observations to support commodity price forecasting.

### Forecasting Pipeline

```text
Historical Mandi Data
        ↓
Data Selection & Validation
        ↓
Chronological Sorting
        ↓
Feature Engineering
        ↓
Model Training
        ↓
Model Evaluation
        ↓
Future Price Estimation
```

### Forecast Horizons

| Forecast | Period |
|---|---|
| Short-term | 3 Days |
| Weekly | 7 Days |
| Monthly | 30 Days |
| Long-term | 60 Days |

### Model Evaluation

The project uses appropriate regression evaluation metrics:

- **MAE:** Mean Absolute Error.
- **RMSE:** Root Mean Squared Error.

Forecast reliability depends on the quantity and quality of historical observations. The application should indicate when there is insufficient data instead of presenting unsupported predictions.

---

## 📊 07 | Agricultural Data Source

**Primary Source:** [Open Government Data Platform India](https://www.data.gov.in/)

**Dataset:** Current Daily Price of Various Commodities from Various Markets (Mandi).

### Dataset Parameters

| Field | Description |
|---|---|
| State | State of the reporting market |
| District | District name |
| Market | Mandi / market name |
| Commodity | Agricultural commodity |
| Variety | Commodity variety |
| Grade | Commodity grade |
| Arrival Date | Date of market arrival |
| Minimum Price | Recorded minimum price |
| Maximum Price | Recorded maximum price |
| Modal Price | Recorded modal price |

**Data transparency matters:** The displayed prices reflect imported dataset records and are not necessarily live market prices. Geographic coverage depends on the available dataset. Verify the price unit before using it for financial calculations.

---

## ⚙️ 08 | Installation & Setup

### Prerequisites

- Python installed.
- Git installed.
- VS Code or another Python IDE.
- Internet connection for installing dependencies and optional AI integration.

### Step 1 — Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/MandiMind-KrushiAI.git
```

### Step 2 — Enter the Project Directory

```bash
cd MandiMind-KrushiAI
```

### Step 3 — Create Virtual Environment

```bash
python -m venv .venv
```

### Step 4 — Activate Environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6 — Configure Optional Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Never publish your real API key, credentials, or private farmer information.

### Step 7 — Launch MandiMind

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

---

## 🌍 09 | Real-World Impact

<div align="center">

| 🌱 Farmer Benefit | 💡 Value |
|---|---|
| Market Awareness | Understand available mandi prices |
| Price Comparison | Explore differences across markets |
| Trend Analysis | Understand historical movements |
| Predictive Insights | Explore data-supported price estimates |
| AI Assistance | Interpret market information more easily |
| Informed Decisions | Support smarter selling strategies |

</div>

### Why MandiMind?

- 🌾 **Agriculture First:** Built around farmer-oriented market intelligence.
- 📊 **Data-Driven:** Converts structured records into useful insights.
- 🤖 **AI-Enabled:** Combines machine learning and conversational AI.
- 📈 **Interactive:** Presents information through charts and dashboards.
- 🌍 **Expandable:** Designed to incorporate additional locations and datasets.

---

## 🚀 10 | Future Scope

- 🌐 Verified real-time mandi price API integration.
- 🗣️ Regional language and voice-based assistance.
- 📱 Dedicated mobile application.
- 📍 GPS-enabled nearby mandi discovery.
- 🌦️ Weather-based agricultural intelligence.
- 🔔 Price alerts and notifications.
- 🧠 Enhanced forecasting with larger historical datasets.
- 🌾 Integration with additional agricultural information sources.

---

## 🎓 11 | Project Information

| Detail | Information |
|---|---|
| Project | MandiMind |
| Parent Platform | KrushiAI – Intelligent Farming Platform |
| Domain | AI, ML, AgriTech & Data Analytics |
| Application Type | Web-Based Agricultural Intelligence Platform |
| Institution | Sanjivani College of Engineering, Kopargaon |
| Academic Year | 2026–2027 |
| Developed By | Sakshi Ramdas Zurale & Project Team |

---

## 💚 Our Vision

<div align="center">

<img src="https://images.unsplash.com/photo-1499529112087-3cb3b73cec95?w=900&auto=format&fit=crop&q=85" width="85%" alt="Golden agricultural field" />

### 🌾 Technology Should Reach Every Farmer.

We believe that intelligent technology can make agricultural information more accessible, understandable, and useful.

MandiMind aims to transform market data into meaningful agricultural intelligence — helping farmers explore opportunities and make informed decisions.

**Know the Market. Understand the Trends. Make Smarter Decisions.**

<br/>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:14532D,50:16A34A,100:84CC16&height=120&section=footer" width="100%" />

**Made with 💚 for Indian Agriculture 🇮🇳**

</div>
