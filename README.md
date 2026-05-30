# AI Job Scout — Autonomous Job Search System

> Built by [Sarath K Anoop](https://linkedin.com/in/sarathkanoop) using Claude AI + Apify + Telegram Bot API

An autonomous AI agent that scans LinkedIn, Naukri, Wellfound, and Internshala daily, scores every job against your resume using AI, and sends an instant Telegram alert only for high-quality matches (85+ score) posted in the last 48 hours.

---

## How It Works

```
10:00 AM Daily
      |
      v
Scrape LinkedIn + Naukri + Wellfound + Internshala
      |
      v
Filter: Fresher / Intern / 0-2 yrs / Relevant domains only
      |
      v
AI Scoring (0-100) against your resume & profile
      |
      v
85+ score from LinkedIn/Naukri/Wellfound → Telegram Alert
Internshala → In-app only (no alert)
Below 70 → Skipped
```

---

## Tech Stack

| Component | Tool |
|---|---|
| Automation Runtime | Claude Cowork (Anthropic) |
| Job Scraping | Apify Actors |
| Scheduling | Claude Scheduled Tasks (Cron: `0 10 * * *`) |
| Notifications | Telegram Bot API |
| AI Scoring | Claude AI |

---

## Apify Actors Used

| Platform | Actor |
|---|---|
| LinkedIn | `curious_coder/linkedin-jobs-scraper` |
| Internshala | `logiover/internshala-scraper` |
| Naukri | `muhammetakkurtt/naukri-job-scraper` |
| Wellfound | `orgupdate/wellfound-jobs-scraper` |

---

## Setup Guide

### 1. Telegram Bot Setup

1. Open Telegram → search **@BotFather**
2. Send `/newbot` → give name and username
3. Copy the **Bot Token** (format: `123456789:AAFabc...`)
4. Open your bot → send any message (e.g. "hi")
5. Visit in browser:
   ```
   https://api.telegram.org/bot{YOUR_TOKEN}/getUpdates
   ```
6. Copy the `"id"` inside `"chat"` — that is your **Chat ID**

### 2. Profile Configuration

Edit `profile_config.md` with your:
- Target roles
- Experience level
- Preferred locations
- Key skills
- Work mode preference

### 3. Scheduled Task

Copy the prompt from `scheduled_task_prompt.md` into Claude Scheduled Tasks with cron: `0 10 * * *`

---

## Scoring Logic

| Score | Meaning |
|---|---|
| 90-100 | Perfect match + recent + strong company |
| 85-89 | Strong match, fresher friendly → **Telegram alert** |
| 70-84 | Good match, minor gaps → shown in app only |
| Below 70 | Skipped |

---

## Alert Format (Telegram)

```
🚀 95/100 - GenAI / AI-ML Intern at Ocwen Financial
📍 Bengaluru Hybrid | Internship | Posted: May 28
✅ LLMs, RAG, Prompt Engineering - exact resume match
✅ Python + Scikit-learn - all present
✅ Paid ₹30,000/month
❌ Missing: Azure OpenAI (minor)
👉 Apply: [URL]
```

---

## Files in This Repo

| File | Description |
|---|---|
| `README.md` | This file |
| `scheduled_task_prompt.md` | Full AI agent prompt for Claude |
| `telegram_setup.md` | Step-by-step Telegram bot guide |
| `profile_config.md` | User profile template |

---

## Author

**Sarath K Anoop** — Data Science & GenAI enthusiast
- LinkedIn: [linkedin.com/in/sarathkanoop](https://linkedin.com/in/sarathkanoop)
- GitHub: [github.com/sarathk31](https://github.com/sarathk31)
- Email: sarathkanoop7@gmail.com
