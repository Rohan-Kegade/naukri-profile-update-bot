# Naukri Profile Update Bot

A small Selenium script that logs into your Naukri account and re-saves your profile name several times, so the profile registers fresh activity and stays visible to recruiters.

## How it works

```
open Naukri profile page ──► log in (types like a human: random delays)
        ──► open the profile
        ──► repeat 10 times: edit name field ► type your name ► Save ► refresh ► wait 3 min
        ──► log out and close the browser
```

Typing, clearing and clicking use randomised pauses, and the browser stays visible while it runs. One full run takes roughly half an hour.

## Quick start

You need Python 3.10+ and Google Chrome. The matching ChromeDriver is downloaded automatically.

```bash
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
pip install python-dotenv      # used by master.py but not listed in requirements.txt
cp .env-sample .env            # then fill in your details
python master.py
```

## Configuration

Create a `.env` file (it is gitignored, so your password stays on your machine):

| Variable | What it does |
|---|---|
| `URL` | Naukri profile page, `https://www.naukri.com/mnjuser/profile` |
| `USER_NAME` | Your Naukri login email or username |
| `PASSWORD` | Your Naukri password |
| `PROFILE_NAME` | The name to re-type and save (use your current name, so nothing changes) |

The number of repeats and the wait between them are set in `master.py`.

## Tech stack

Python · Selenium · webdriver-manager · python-dotenv

## Project structure

```
master.py        login, profile edit loop, logout
DriverSetup.py   Chrome driver options
.env-sample      template for your settings
```

## Notes and limitations

- Naukri may change its page, which would break the element selectors in `master.py`.
- Automated logins can go against a site's terms of use. This is meant for personal use on your own account, at your own risk.
- The script runs once and exits. To run it regularly, schedule it with Windows Task Scheduler or cron.
- The browser opens visibly. There is no headless mode yet.
