# The Food Court – Restaurant Review Website

A full-stack restaurant review website built with **HTML, CSS, JavaScript, Flask and SQLite**. Users can browse restaurants, view ratings and submit their own reviews. The site was deployed on PythonAnywhere, and its traffic was analysed with Google Analytics.

Group project for the **Web Data Analysis** course (2026).

**Live demo:** https://the-food-court-ashen.vercel.app

![Home page](docs/screenshots/home.png)

## Features

- **Restaurant listing** with categories and star ratings.
- **Review form** with client-side validation in JavaScript (name, restaurant, rating 1–5, comment length).
- **Server-side validation** in Flask before a review is saved.
- **SQLite database** (Flask-SQLAlchemy) that stores reviews with a timestamp.
- **Admin panel** (Flask-Admin) to view and manage submitted reviews.
- **Deployment** on PythonAnywhere, with **Google Analytics** tracking on the live site.

| Restaurants | Add review |
|---|---|
| ![Restaurants page](docs/screenshots/restaurants.png) | ![Add review page](docs/screenshots/add_review.png) |

## Tech Stack

- **Front end:** HTML5, CSS3, JavaScript
- **Back end:** Python, Flask, Flask-SQLAlchemy, Flask-Admin
- **Database:** SQLite
- **Deployment & analytics:** PythonAnywhere, Google Analytics (gtag.js)

## Project Structure

```
├── app.py              # Flask routes, form handling, admin panel
├── models.py           # Review database model
├── templates/          # index, restaurant, add_review, about (Jinja2 + url_for)
├── static/
│   ├── style.css       # site styling
│   └── script.js       # review-form validation
├── docs/screenshots/   # page screenshots
└── requirements.txt
```

## Run Locally

```bash
pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:5000`. The SQLite database (`instance/reviews.db`) is created automatically on first run. The admin panel is at `/admin`.

## Vercel Demo Deployment

The original site was deployed on PythonAnywhere. A demo copy is also deployed on Vercel. Vercel functions can only write to `/tmp`, so on Vercel the app stores its SQLite database there. **Reviews submitted on the demo are temporary and are cleared when the server restarts.**

The only code change from the original course submission is one line in `app.py`. It sets the Flask `instance_path` to `/tmp/instance` when the `VERCEL` environment variable is present. Locally, the app behaves exactly as before.

## Analytics Results

After deployment, Google Analytics tracked the site for two days in May 2026:

- **119 active users**, all of them new visitors, and **978 events**.
- Traffic peaked on 4 May, then dropped, likely after the link was first shared.
- Most users came from Jeddah, followed by Dammam, Madinah and Riyadh.
- All 25 page views were on the Home page, so users did not explore beyond it.

![Google Analytics overview](docs/screenshots/google_analytics.png)

**Recommendations from the report:**
- Add new content regularly to bring users back.
- Improve navigation so users explore beyond the Home page.
- Promote the site consistently after launch.

## Team & Contributions

| Member | Role |
|---|---|
| **Alaa Alshehri** | Designed and developed the website structure in HTML for all pages |
| Lujain Alqarni | Styling and interactivity (CSS, JavaScript) |
| Joud Alotaibi | Back-end logic and database (Flask, SQLite) |
| Lamar Pohsu | Deployment and configuration on PythonAnywhere |

## Limitations & Future Work

This was a course project, so the code has some limitations:
- The secret key is hard-coded.
- The admin panel has no login.
- Restaurant data is static HTML.

Planned improvements:
- User authentication.
- Image uploads with reviews.
- Filtering and sorting restaurants.
- Restaurant data from an external API.
