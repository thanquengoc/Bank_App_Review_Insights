# Bank App Review Insights

> Turn thousands of Google Play reviews of Vietnamese banking apps into clear, actionable insights using AI.

![status](https://img.shields.io/badge/status-in%20progress-orange)
![python](https://img.shields.io/badge/Python-crawler-blue)
![gemini](https://img.shields.io/badge/Gemini-AI%20labeling-purple)
![apps script](https://img.shields.io/badge/Google%20Apps%20Script-web%20app-green)

---

## 1. Business problem

Banking apps get many reviews every day. Product teams do not have time to read them all.
They need to know:

* What do users complain about most? (login/OTP, transfer errors, eKYC, UI, customer service…)
* Which app has fewer problems than its competitors?
* Did a new app version make things better or worse?

## 2. Solution

<!-- TODO: replace with a real architecture image in docs/images/ when ready -->

```mermaid
flowchart LR
    A[Google Play reviews] -->|Python crawler| B[(Google Sheets)]
    B -->|new reviews| C[Gemini AI<br/>label issue + sentiment]
    C --> B
    B --> D[Web dashboard<br/>Apps Script]
    D --> E[Insight report<br/>for product team]
```

1. **Crawl** reviews of several banking apps from Google Play (Python).
2. **Store** them in Google Sheets. Each review has a unique `reviewId`, so it is never processed twice.
3. **Label** each review with Gemini: issue type, sentiment, short summary.
4. **Show** results on a web dashboard: compare apps, track issues over time and by app version.
5. **Report** key insights and feature requests (as user stories) for the product team.

## 3. Features

* [ ] Crawl reviews for multiple banking apps
* [ ] AI issue labeling with a fixed label list
* [ ] Competitor comparison dashboard
* [ ] Issue trend by month and by app version
* [ ] Feature requests to user stories
* [ ] Export results to Excel
* [ ] (Optional) Daily auto-update with a time-driven trigger

## 4. Tech stack

| Part | Tool |
|---|---|
| Data collection | Python, `google-play-scraper`, pandas |
| Storage | Google Sheets |
| AI | Google Gemini API |
| Web app & dashboard | Google Apps Script, HTML, Bootstrap, Google Charts |

## 5. Data

## Dataset

- 2,000 reviews crawled from Google Play Store
- 400 reviews each from 5 Vietnamese banking apps: MBBank, VCB Digibank, Techcombank Mobile, TPBank Mobile, VPBank NEO
- Crawled: December 2026
- Every review labeled by Google Gemini for issue category, sentiment, and a short summary

| Item | Value |
|---|---|
| Apps | TBD (e.g. VCB Digibank, MB Bank, Techcombank, TPBank) |
| Period | TBD |
| Number of reviews | TBD |
| Fields | reviewId, app, rating, content, date, appVersion, thumbsUp |

**Privacy:** reviewer names and avatars are removed. Only a small anonymized sample is in `data/sample/`.

## 6. Key insights

## Key Insights

1. **Rating gap across the same industry**: MBBank has the highest average rating (3.67/5), while TPBank Mobile has the lowest (2.22/5), a 1.45 point gap among apps serving the same market.
2. **Performance is an industry wide pain point**: "Performance (freezing, lag, crash)" is a top 2 complaint for 4 out of 5 banking apps, not isolated to any single one.
3. **VCB Digibank's standout issue**: Login/authentication problems and transaction errors are reported noticeably more by VCB Digibank users than by users of the other 4 apps, despite VCB being a major bank.

## 7. Demo

## Dashboard

![Dashboard overview](docs/images/dashboard-overview.png)

Live demo: https://script.google.com/macros/s/AKfycbwVt9_1ggLCDGqgR25OOZwYRSiIo9PmLL8x4cjTQTjb_aav829Ajfflc4w9zSWBmbs/exec

## 8. How to run

### 8.1 Crawl reviews

```bash
cd crawler
pip install -r requirements.txt
# TODO: add crawl command
```

### 8.2 Set up the web app

1. Create a Google Sheet and a new Apps Script project.
2. Copy the files in `apps-script/` into the project.
3. In **Project Settings to Script Properties**, add:

| Property | Value |
|---|---|
| `SPREADSHEET_ID` | ID of your Google Sheet |
| `GEMINI_API_KEY` | Your Gemini API key (never commit it) |
| `GEMINI_MODEL` | e.g. `gemini-3.5-flash-lite` |

4. Run `setup()` once, then **Deploy to Web app**.

## 9. Project structure

```
bank-app-review-insights/
├── crawler/        # Python crawler for Google Play reviews
├── apps-script/    # Code.gs, Index.html, appsscript.json
├── data/
│   ├── raw/        # full crawled data (not pushed to GitHub)
│   └── sample/     # small anonymized sample
└── docs/images/    # screenshots, GIF, diagrams
```

## 10. Limitations

* AI labels are suggestions and may be wrong. A sample is checked by hand.
* Google Play reviews do not represent all users.
* This is a student project for learning purposes.

## 11. Author

**Ngoc**, Business Analytics student, Eastern International University (EIU)
<!-- TODO: add LinkedIn / email -->

Built for the course assignment *Real Project: Apply AI*.

Developed with the help of Claude (AI coding assistant). The AI inside the app is Google Gemini.
