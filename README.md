# 🌾 MandiMind

### AI-Powered Agricultural Market Price Intelligence & Prediction System

\<p align="center">
&#x20; \<strong>Empowering Farmers with Data. Enabling Smarter Agricultural Decisions.\</strong>
\</p>

\<p align="center">
&#x20; 🌱 Smart Agriculture \&nbsp; | \&nbsp; 🤖 Artificial Intelligence \&nbsp; | \&nbsp; 📊 Market Intelligence \&nbsp; | \&nbsp; 🚜 Farmer Empowerment
\</p>

---

## 🌿 About the Project

**MandiMind** is an AI-powered agricultural market intelligence platform designed to help farmers make informed selling decisions through accessible market information, historical price analysis, and machine learning-based price forecasting.

Agricultural commodity prices vary across states, districts, and mandis. Farmers often face difficulties finding reliable market information, comparing prices, and understanding market trends.

MandiMind addresses this challenge by bringing agricultural market data, interactive visualizations, predictive analytics, and an AI-powered assistant into one unified platform.

The platform transforms raw mandi price records into meaningful insights that support smarter, data-driven agricultural decisions.

## 🎯 Project Objectives

- Provide easy access to available agricultural market prices.
- Help farmers compare commodity prices across different markets.
- Analyse historical price movements and market trends.
- Generate future price estimates using machine learning when sufficient historical data is available.
- Offer an AI assistant for understanding market information.
- Present complex agricultural data through a simple and farmer-friendly interface.

## ✨ Key Features

### 👨‍🌾 1. Farmer Profile & Authentication

- Farmer registration and login.
- Personalised farmer profile.
- User-specific access to platform features.

### 💹 2. Price Intelligence

- Search agricultural commodities by crop and location.
- Explore available market prices across supported regions.
- View minimum, maximum, and modal prices.
- Identify the reporting date and market details.
- Compare prices across available mandis.

### 📈 3. Market Trends & Analytics

- Interactive agricultural price visualizations.
- Historical price analysis.
- Commodity-wise market insights.
- Market comparisons and trend exploration.
- Data-driven understanding of price movements.

### 🔮 4. AI-Based Price Forecasting

- Machine learning-based commodity price forecasting.
- Forecast horizons of:
  - 3 Days
  - 7 Days
  - 30 Days
  - 60 Days
- Historical data-based feature engineering.
- Model evaluation using appropriate regression metrics.
- Forecast availability depends on sufficient historical observations.

### 🤖 5. AI Agricultural Assistant

- Conversational interface for agricultural market queries.
- Helps explain price information and market trends.
- Provides insights based on available project data.
- Optional Gemini API integration for AI-generated explanations.

### 🏪 6. Mandi Finder & Market Information

- Explore available mandi and market information.
- Support market discovery based on available location data.
- Help farmers understand the markets represented in the dataset.

### 🩺 7. Data Model Health

- Monitor imported market records.
- View dataset statistics.
- Inspect data availability and quality.
- Understand the latest reporting date and supported market coverage.

---

## 🏗️ System Architecture

```text
        🌾 GOVERNMENT MANDI PRICE DATA
                     |
                     ▼
          📂 CSV DATA COLLECTION
                     |
                     ▼
          🧹 DATA PREPROCESSING
       Validation | Cleaning | Deduplication
                     |
                     ▼
             🗄️ SQLITE DATABASE
                     |
          ┌──────────┼──────────┐
          ▼          ▼          ▼
     💹 PRICE     📈 MARKET   🔮 ML PRICE
   INTELLIGENCE    TRENDS     FORECASTING
          |          |          |
          └──────────┼──────────┘
                     |
                     ▼
             🤖 AI ASSISTANT
                     |
                     ▼
          👨‍🌾 FARMER DASHBOARD
                     |
                     ▼
        SMARTER SELLING DECISIONS
```

## 🔄 Working Methodology

| Stage | Process             | Description                                                               |
| ----- | ------------------- | ------------------------------------------------------------------------- |
| 1     | Data Collection     | Obtain agricultural market price data from available government datasets. |
| 2     | Preprocessing       | Clean, validate, and standardise collected records.                       |
| 3     | Data Storage        | Store processed market records in SQLite.                                 |
| 4     | Data Analysis       | Retrieve commodity prices and analyse market trends.                      |
| 5     | Feature Engineering | Prepare historical and time-based features for forecasting.               |
| 6     | Machine Learning    | Train and evaluate price prediction models.                               |
| 7     | AI Integration      | Generate conversational explanations using available market insights.     |
| 8     | Visualization       | Present results through interactive charts and dashboards.                |

## 🛠️ Technology Stack

| Technology   | Purpose                               |
| ------------ | ------------------------------------- |
| Python       | Core programming language             |
| Streamlit    | Interactive web application           |
| Pandas       | Data manipulation and preprocessing   |
| NumPy        | Numerical operations                  |
| SQLite       | Database management                   |
| Scikit-learn | Machine learning and forecasting      |
| Plotly       | Interactive charts and visualizations |
| Gemini API   | Optional AI assistant integration     |
| HTML & CSS   | Interface styling and customization   |

## 🧠 Machine Learning Approach

MandiMind uses historical agricultural market observations to support price forecasting.

The forecasting workflow includes:

1. Selecting the relevant commodity and market data.
2. Preparing chronological historical observations.
3. Creating lag-based, rolling, and calendar-related features where appropriate.
4. Training regression models.
5. Evaluating predictions using metrics such as:
   - Mean Absolute Error (MAE)
   - Root Mean Squared Error (RMSE)
6. Generating future estimates for supported forecast horizons.

**Important:** Forecasts are data-dependent. Reliable historical observations are required for meaningful model training and evaluation. The system should not present unsupported predictions when the available data is insufficient.

## 📊 Data Source & Coverage

The project is designed to work with agricultural mandi price datasets, including government-published market records.

**Primary data source:**

- [Open Government Data Platform India](https://www.data.gov.in/)

**Dataset:** Current Daily Price of Various Commodities from Various Markets (Mandi).

The available dataset includes fields such as:

- State
- District
- Market
- Commodity
- Variety
- Grade
- Arrival Date
- Minimum Price
- Maximum Price
- Modal Price

The geographical and commodity coverage depends on the imported dataset. New datasets can be added to expand available coverage.

> **Data transparency:** Displayed prices represent the latest records imported into the application, not necessarily live market prices. Price units should be verified against the source dataset before using them for financial calculations.

## 🖥️ Application Modules

| Module             | Main Function                              |
| ------------------ | ------------------------------------------ |
| Farmer Profile     | Registration, login and farmer information |
| Price Intelligence | Commodity price lookup                     |
| Price Forecast     | Machine learning-based price estimates     |
| Market Trends      | Historical analysis and visualizations     |
| Mandi Finder       | Market discovery                           |
| AI Assistant       | Conversational market insights             |
| Data Model Health  | Dataset and model monitoring               |

## 🚀 Installation & Setup

Follow these steps to run MandiMind locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/MandiMind-KrushiAI.git
```

### 2. Navigate to the Project Folder

```bash
cd MandiMind-KrushiAI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

If Gemini integration is enabled, create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key or private credentials to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

> Make sure the project data files and database are available in their expected locations before starting the application.

## 🌱 Advantages of MandiMind

- **Farmer-Centric:** Designed to make market information easier to understand.
- **Data-Driven:** Uses structured agricultural market records.
- **Market Comparison:** Helps explore prices across available markets.
- **Predictive Insights:** Supports machine learning-based price estimation.
- **Interactive Analytics:** Presents information through visual dashboards.
- **AI Assistance:** Makes market insights easier to interpret.
- **Expandable:** Can incorporate additional states, markets, crops, and datasets.

## 🔮 Future Enhancements

- Real-time mandi price integration through verified APIs.
- More comprehensive historical agricultural datasets.
- Improved forecasting models and model comparison.
- Multilingual interface for regional farmers.
- Voice-based AI assistant.
- Mobile-friendly farmer application.
- GPS-enabled nearby mandi discovery.
- Weather and crop-demand intelligence.
- Notifications for important market price changes.

## 🎓 Project Information

**Project Name:** MandiMind

**Parent Project:** KrushiAI – Intelligent Farming Platform: From Crop Selection to Market Profit

**Project Domain:** Artificial Intelligence | Machine Learning | Agricultural Technology | Data Analytics

**Project Type:** Academic / Final-Year Engineering Project

**Developed by:** Sakshi Ramdas Zurale & Project Team

**Institution:** Sanjivani College of Engineering, Kopargaon

## 💚 Our Vision

We believe that farmers deserve access to meaningful information, intelligent technology, and better opportunities.

MandiMind aims to bridge the gap between agricultural market data and farmer decision-making by transforming information into actionable intelligence.

\<p align="center">
&#x20; \<strong>🌾 MandiMind — Know the Market. Understand the Trends. Make Smarter Decisions.\</strong>
\</p>

---

\<p align="center">   Made with 💚 for Indian Agriculture 🇮🇳 \</p>
