# Flight Data Analysis & Visualization System

A Python-based utility designed to process airport departure data, perform statistical analysis on flight patterns, and generate visual histograms. This project was developed as part of a Computer Science coursework module.

## 📁 Project Structure

* `run.py`: The main application logic, including data validation, processing, and the user interface loop.
* `graphics.py`: A simple object-oriented graphics library used to render the flight histograms.
* `LHR2024.csv`: Sample data for London Heathrow (2024).
* `AMS2025.csv`: Sample data for Amsterdam Schiphol (2025).
* `results.txt`: (Auto-generated) A text file where the analysis results are saved after each run.

## 🚀 Getting Started

### Prerequisites
* Python 3.x installed on your machine.
* Ensure `graphics.py` is in the same directory as `run.py`.

### Running the Program
1. Open your terminal or command prompt.
2. Navigate to the project folder.
3. Execute the script:
   ```bash
   python run.py
   ```

## 🛠️ Features

* **Input Validation:** Robust checks for 3-letter city codes (e.g., LHR, AMS) and year ranges (2000–2025).
* **Data Analysis:**
    * Total flight counts and terminal-specific departures.
    * Distance-based filtering (flights under 600 miles).
    * Airline-specific statistics for British Airways (BA) and Air France (AF).
    * Weather impact analysis (rainy hour counts and temperature thresholds).
    * Identification of least common destinations.
* **Visualizations:** Generates a dynamic histogram showing hourly departure frequencies for selected airlines.
* **Persistence:** Automatically appends all processed results to a local `results.txt` file for record-keeping.

## 📊 Sample Data for Testing
You can use the following inputs to test the system immediately:
* **City:** `LHR` | **Year:** `2024`
* **City:** `AMS` | **Year:** `2025`

## ⚖️ License
This project is for educational purposes.