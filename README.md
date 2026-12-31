# Log Threat Detector

## What problem does it solve?
Checking login logs by hand is slow, and attacks can be missed. This Python tool reads a log file and automatically flags suspicious logins. I tested it on sample data.

## How to run it
1. Install Python.
2. Keep detector.py and logins.csv in the same folder.
3. Run: python detector.py
4. Alerts appear in the terminal and are saved in alerts.csv.
5. Open the .pbix file in Power BI to see the dashboard.

## Detection rules
- Brute force: 3 failed logins from the same IP within 10 minutes.
- Unusual-hour login: a successful login before 7 AM or from 9 PM onwards.

## Results
The tool raised 2 alerts for IP 203.0.113.50: one brute force and one unusual-hour login.

 # Note:
 Your rules are 3 failed logins from one IP within 10 minutes, and a successful login before 7 AM or from 9 PM onwards. Say clearly that the data is sample data.
