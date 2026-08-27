# 🎧 Spotify Music Trends & Audio Features Dashboard

An interactive **Plotly Dash** web application exploring the Spotify Tracks dataset — genre popularity, audio characteristics, explicit content patterns, and duration-based audio trends.

Built as an end-to-end **Data Science & Visualization portfolio project**, covering the complete lifecycle from raw dataset cleaning and feature engineering to an interactive web dashboard deployment.

## 📊 Project Overview

| Attribute | Details |
|---|---|
| **Dataset** | [Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset) (Kaggle) |
| **Data Pipeline** | ~114,000 raw tracks → ~11,000 cleaned, sampled, and feature-engineered tracks |
| **Stack** | Python, Plotly Dash, `dash-bootstrap-components` (CYBORG Dark Theme) |
| **Visualizations** | 13 Interactive charts covering Comparisons, Relationships, Distributions, and Trends |
| **Interactivity** | Multi-select Genre dropdown, Popularity range slider, and Explicit/Clean filter |

## 🖼️ Dashboard Preview

![image1](images/image1.jpeg)

![image2](images/image2.jpeg)

![image3](images/image3.jpeg)

![image4](images/image4.jpeg)

## 📈 Dashboard Architecture & Analytics

The interactive application is structured into comprehensive analytical sections:

### 1. Comparison Analysis
- **Column Chart:** Average Popularity score per selected genre.
- **Horizontal Bar Chart:** Top 10 Artists by track frequency with custom padding for long name visibility.
- **Stacked Bar Charts:** Explicit vs. Clean content breakdown and Major vs. Minor musical key distribution by genre.
- **Clustered Column Chart:** Energy vs. Danceability comparative breakdown by genre.
- **Clustered Bar Chart:** Acousticness vs. Instrumentalness analysis across genres.

### 2. Audio Feature Relationships
- **Scatter Plot:** Energy vs. Loudness correlation across tracks.
- **Bubble Chart:** Danceability vs. Valence relationship (Bubble Size = Popularity score).

### 3. Distributions
- **Histogram:** Overall Popularity score density across filtered tracks.
- **Box Plot:** Track Duration distribution spread grouped by genre.
- **Violin Chart:** Tempo density distribution spread across musical genres.

### 4. Trends across Duration
- **Line Chart:** Average Popularity trends aggregated over ordered track duration buckets.
- **Area Chart:** Energy & Danceability intensity trends across duration intervals.

## 🎛️ Interactive Controls & Callbacks

A dynamic unified Dash Callback pipeline handles multi-input filtering and recalculates KPIs instantly:
- **Genre Multi-Select Dropdown:** Include/exclude specific music genres.
- **Popularity Range Slider:** Limit dataset display to a specific popularity window (0–100).
- **Content-Type Checklist:** Include or exclude explicit/clean tracks seamlessly.

## 📁 Repository Structure

```text
spotify-audio-trends-dashboard/
├── app.py                      # Main Plotly Dash web application
├── data/
│   ├── raw_data.csv            # Raw Spotify Kaggle dataset
│   └── cleaned_data.csv        # Cleaned & feature-engineered dataset
├── notebooks/
│   └── preprocessing.ipynb     # Data cleaning, outlier handling & feature engineering
├── images/
│   ├── image1.jpeg             # Dashboard overview preview
│   ├── image2.jpeg             # Genre selection filter preview
│   ├── image3.jpeg             # Popularity range slider preview
│   └── image4.jpeg             # Top artists analysis preview
├── assets/
│   └── style.css               # Spotify dark theme styling overrides
├── README.md                   # Project documentation
└── requirements.txt            # Python dependencies