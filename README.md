
# 🚲 Bike Sharing Demand Analysis

An interactive data analytics dashboard built with **Python and Streamlit** to explore bike-sharing rental patterns, understand user behavior, and investigate how weather and seasonal conditions affect rental demand.

## 🔗 Project Links

- **Live Dashboard:** [Coming Soon](#)
- **GitHub Repository:** [Bikes-Sharing-Streamlit-App](https://github.com/AhmedEssamSaber/Bikes-Sharing-Streamlit-App)
- **Demo Video:** [Add Demo Link](#)

---

## 🎯 Project Objective

The main objective is to answer the following question:

**What drives the number of bike rentals, and when is demand highest?**

The analysis explores rental trends, peak hours, user types, weather conditions, and seasonal patterns to identify factors influencing bike-sharing demand.

## 📊 Dashboard Features

- **Interactive Filters:** Filter data by date range, year, season, weather, day type, month, and hour.
- **Key Performance Indicators:** Monitor total rentals, average rentals, registered and casual users, and peak rental hours.
- **Rental Trends:** Analyze daily rental patterns and hourly demand.
- **User Behavior:** Compare casual and registered users.
- **Weather Analysis:** Investigate the relationship between temperature, weather conditions, and rentals.
- **Seasonal Analysis:** Compare bike rental demand across different seasons.
- **Hourly Patterns:** Explore rental distributions using weekday-hour heatmaps.
- **Dynamic Insights:** Generate insights based on the selected filters.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| Plotly | Interactive data visualization |
| Streamlit | Dashboard development |
| Git & GitHub | Version control and project hosting |

## 📁 Project Structure

```text
Bikes-Sharing-Streamlit-App/
│
├── app.py
│
├── pages/
│   ├── dashboard.py
│   ├── rental_trends.py
│   ├── user_behavior.py
│   ├── weather_analysis.py
│   └── hourly_patterns.py
│
├── utils/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── analysis.py
│   └── figures.py
│
├── data/
│   └── hour.csv
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 📂 Dataset

The project uses the **Bike Sharing Dataset** provided by the UCI Machine Learning Repository.

- **Source:** [UCI Bike Sharing Dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset)
- **Dataset:** Hourly bike rental records.
- **Period:** 2011–2012.
- **Target Variable:** `cnt` (Total number of bike rentals).

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AhmedEssamSaber/Bikes-Sharing-Streamlit-App.git

cd Bikes-Sharing-Streamlit-App
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 📈 Key Questions Explored

1. What are the busiest hours for bike rentals?
2. How does demand differ between working days and weekends?
3. Which seasons have the highest rental demand?
4. How do weather conditions affect bike rentals?
5. What is the relationship between temperature and rental demand?
6. What is the difference between casual and registered users?
7. How do rental patterns change throughout the week?

## 🚀 Deployment

The application is deployed using **Streamlit Community Cloud**.

- **Live Application:** [Add Deployment URL Here](https://acnygaavtkwtbfdpzappaxe.streamlit.app/)

## 👨‍💻 Author

**Ahmed Essam**

- GitHub: [AhmedEssamSaber](https://github.com/AhmedEssamSaber)

---

⭐ If you find this project useful, feel free to star the repository!
