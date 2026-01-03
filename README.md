# Live War & Crisis Intelligence Dashboard

## Overview

This project is a real-time intelligence dashboard designed to monitor and analyze global conflict and crisis situations. It leverages the GDELT Project API to fetch live news data, processes it to identify escalation events, and uses machine learning (LSTM) to forecast potential future intensity. The application provides a geospatial view of events and calculates tension scores to aid in situational awareness.

## Features

-   **Real-time Data Ingestion**: Fetches live news articles and event data from the GDELT Project API.
-   **AI-Powered Forecasting**: Utilizes a Long Short-Term Memory (LSTM) neural network (built with TensorFlow/Keras) to predict future escalation trends based on historical event frequency.
-   **Geospatial Visualization**: Interactive maps powered by Folium to visualize the location of conflict events.
-   **Sentiment & Tension Analysis**: Analyzes news content to compute tension scores and identify negative sentiment trends.
-   **Event Filtering**: Automatically filters for high-impact keywords (e.g., "attack", "explosion", "military") to focus on relevant crisis data.
-   **Interactive Dashboard**: Built with Streamlit for a responsive and user-friendly interface.

## Technologies Used

-   **Python**: Core programming language.
-   **Streamlit**: Web framework for the interactive dashboard.
-   **TensorFlow & Keras**: Deep learning framework used for the LSTM forecasting model.
-   **Pandas & NumPy**: Data manipulation and numerical analysis.
-   **Folium**: Geospatial data visualization.
-   **Scikit-learn**: Data preprocessing (MinMaxScaling).
-   **GDELT API**: Source for global event data.
-   **Requests**: HTTP library for API communication.

## Project Structure

-   `app.py`: The main entry point for the Streamlit application.
-   `gdelt_fetcher.py`: Module responsible for querying the GDELT API.
-   `data_processor.py`: Handles data cleaning and preparation for the model.
-   `event_filter.py`: Filters raw news data for specific escalation keywords.
-   `lstm_model.py`: Contains the LSTM model architecture and forecasting logic.
-   `gis_map.py`: Generates interactive maps for event visualization.
-   `sentiment.py`: Calculates tension scores based on keyword analysis.
-   `acceleration.py`, `confidence.py`, `intensity.py`, `summary.py`, `timeline.py`: Helper modules for additional metrics and visualizations.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd war_lstm_gis
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the application, execute the following command in your terminal:

```bash
streamlit run app.py
```

The dashboard will open in your default web browser, usually at `http://localhost:8501`.

## Disclaimer

This tool is for informational and research purposes only. Predictions made by the LSTM model are based on historical data patterns and should not be taken as absolute certainty.
