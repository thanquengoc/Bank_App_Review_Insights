# Bank App Review Insights

> Turn thousands of Google Play reviews of Vietnamese banking apps into clear, actionable insights using AI.

![python](https://img.shields.io/badge/Python-crawler-blue)
![gemini](https://img.shields.io/badge/Gemini-AI%20labeling-purple)
![apps script](https://img.shields.io/badge/Google%20Apps%20Script-web%20app-green)
![status](https://img.shields.io/badge/status-complete-brightgreen)

A data driven analysis of Google Play Store reviews for five leading Vietnamese banking apps, powered by Google's Gemini AI.

## Overview

This project investigates a question every product team should ask: what do real users actually think about our app, and where should we focus to improve it?

The pipeline collects 2,000 real user reviews from the Google Play Store, uses Google Gemini to automatically classify each review by issue category and sentiment, and presents the results in an interactive web dashboard designed for quick, decision ready analysis.

Product teams receive far more reviews than they have time to read. This project is built to answer the questions that matter most to them:

* What do users complain about most, and how does that differ by bank?
* Which app delivers a noticeably better or worse experience than its competitors?
* Where should the product team focus first to reduce negative sentiment?

Apps analyzed:

* MBBank
* VCB Digibank
* Techcombank Mobile
* TPBank Mobile
* VPBank NEO

## Features

* Automated crawler for 5 Vietnamese banking apps on Google Play
* AI powered issue category and sentiment labeling with Gemini
* Deduplication logic so the pipeline can be re run safely at any time
* Bank comparison ranking table with best and worst performer highlighted
* Filterable charts: sentiment distribution, top issues, review volume trend
* Monthly review volume trend to spot shifts over time

## Live Demo

[View Live Dashboard](https://script.google.com/macros/s/AKfycbwVt9_1ggLCDGqgR25OOZwYRSiIo9PmLL8x4cjTQTjb_aav829Ajfflc4w9zSWBmbs/exec)

![Dashboard overview](docs/images/dashboard-overview.png)

## Key Insights

**1. A meaningful rating gap exists within the same market.**
MBBank holds the highest average rating (3.67 / 5), while TPBank Mobile has the lowest (2.22 / 5), a gap of 1.45 points among apps serving the same customer base. This indicates a real difference in user experience quality rather than simple variation in brand perception.

**2. Performance issues are an industry wide weak point.**
Excluding general praise, "Performance (freezing, lag, crash)" ranks as the first or second most reported issue for 4 of the 5 apps. This points to a shared engineering challenge across the sector rather than an isolated product decision at any single bank.

**3. VCB Digibank shows a distinct pain point.**
Unlike its competitors, VCB Digibank users report "Login / Authentication (OTP, biometrics, password)" as their top complaint, ahead of performance issues. For a major bank, this is a signal worth prioritizing, since login friction directly affects daily usability and customer trust.

**4. Overall sentiment skews more negative than the average rating suggests.**
Across all 2,000 reviews, negative sentiment outweighs positive sentiment, even though the blended average rating (2.88 / 5) reads as a moderate, "mixed" result. This demonstrates that star ratings alone can understate how strongly users feel about specific problems.

## How It Works

```mermaid
flowchart LR
    A[Google Play Reviews] --> B[Python Crawler]
    B --> C[Google Sheets: Reviews_Raw]
    C --> D[Apps Script + Gemini API]
    D --> E[Google Sheets: Analysis]
    E --> F[Web Dashboard]
```

1. A Python crawler collects reviews directly from the Google Play Store for each of the five banking apps.
2. Raw reviews are imported into a Google Sheet.
3. A Google Apps Script sends reviews to Gemini in batches, requesting a classification of issue category and sentiment, along with a short AI generated summary.
4. Results are written back into an Analysis sheet, with deduplication logic so the script can be safely re run without reprocessing existing reviews.
5. A web dashboard reads the Analysis sheet in real time and renders filterable charts and a bank comparison ranking table.

## Dataset

* 2,000 reviews total, 400 reviews per app
* Source: Google Play Store, official app listings
* Collected: December 2026
* Each review is labeled with an issue category, a sentiment classification (positive, negative, or neutral), and a short AI generated summary
* Reviewer names and avatars are not collected or stored; only the review text, rating, date, and app version are used
* A small anonymized sample is included at `data/sample/sample_reviews.csv`. The full raw dataset is excluded from version control to keep the repository lightweight.

## Tech Stack

* Python (`google-play-scraper`) for data collection
* Google Sheets as the data store
* Google Apps Script for pipeline automation
* Google Gemini API (`gemini-3.5-flash-lite`) for AI classification
* Chart.js for dashboard visualization

## How to Run

### 1. Crawl reviews

```bash
cd crawler
pip install -r requirements.txt
python crawl_reviews.py
```

This saves the full dataset to `data/raw/reviews_raw.csv` and a small anonymized sample to `data/sample/sample_reviews.csv`.

### 2. Set up the data pipeline and dashboard

1. Import the crawled data into a Google Sheet, in a tab named `Reviews_Raw`.
2. Create a bound Google Apps Script project on that Sheet, and add your own `Code.gs` and `Index.html`.
3. In **Project Settings > Script Properties**, add:

| Property | Value |
|---|---|
| `GEMINI_API_KEY` | Your Gemini API key (never commit it) |
| `GEMINI_MODEL` | e.g. `gemini-3.5-flash-lite` |

4. Run `analyzeReviews()` once, or multiple times, it is safe to re run, to label all reviews.
5. Deploy the project as a **Web app** to access the dashboard.

## Project Structure

```
bank-app-review-insights/
├── crawler/
│   ├── crawl_reviews.py
│   └── requirements.txt
├── data/
│   ├── raw/                 (excluded from version control)
│   └── sample/
│       └── sample_reviews.csv
├── docs/
│   └── images/
│       └── dashboard-overview.png
├── .gitignore
└── README.md
```

The AI classification logic and dashboard interface (`Code.gs` and `Index.html`) run inside a Google Apps Script project bound to the Google Sheet. This keeps the Gemini API key secured in Script Properties rather than exposed in a public repository.

## Why This Project

This project was built for a university assignment titled "Real Project Apply AI", with the goal of applying a real AI API to a real world dataset rather than a simplified classroom exercise. The scope was deliberately chosen to reflect the kind of work expected in a Business Analyst role: sourcing real data, using AI to process it at scale, and translating the results into a decision ready dashboard that supports product and customer experience decisions.

## Limitations

* AI generated labels are a strong first pass, not a guarantee of accuracy. A sample was manually spot checked against the review content.
* Google Play reviews represent users who chose to leave feedback, not the entire user base.
* This is a student project built for learning purposes, not an official product audit of any bank listed above.

## Author

**Ngoc**, Business Analytics student, Eastern International University (EIU)

Built for the course assignment *Real Project: Apply AI*.

Developed with the help of Claude (AI coding assistant). The AI inside the app is Google Gemini.