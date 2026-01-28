# System Architecture & Data Flow

## 🔄 Complete Workflow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    WATER RESOURCE MANAGEMENT SYSTEM              │
└─────────────────────────────────────────────────────────────────┘

1️⃣ DATA COLLECTION
   ├─ Aji-1 Dam Website
   │  └─ fetch_dam_data(AJI_URL)
   │     └─ Returns: {area, gross, effective}
   │
   └─ Machchhu Dam Website
      └─ fetch_dam_data(MACHCHHU_URL)
         └─ Returns: {area, gross, effective}

2️⃣ MEAN CALCULATION
   ├─ Input: Two dam dictionaries
   │
   ├─ Process: calculate_mean(aji, machchhu)
   │  ├─ Mean Area = (aji['area'] + machchhu['area']) / 2
   │  ├─ Mean Gross = (aji['gross'] + machchhu['gross']) / 2
   │  └─ Mean Effective = (aji['effective'] + machchhu['effective']) / 2
   │
   └─ Output: {area: 9.29, gross: 50.91, effective: 49.65}

3️⃣ EMAIL PREPARATION
   ├─ Gather data:
   │  ├─ Aji-1 values
   │  ├─ Machchhu values
   │  ├─ Calculated means
   │  └─ Current timestamp
   │
   ├─ Format message: send_means_report()
   │  └─ Professional formatted body
   │
   └─ Email metadata:
      ├─ Subject: "📊 Water Resource Report - 2026-01-28"
      ├─ From: EMAIL_SENDER (from config.py)
      └─ To: EMAIL_RECEIVER (from config.py)

4️⃣ EMAIL SENDING
   ├─ send_email_safe(subject, message_body)
   │  ├─ Create SMTP connection to smtp.gmail.com:587
   │  ├─ Start TLS encryption
   │  ├─ Login with EMAIL_SENDER + EMAIL_PASSWORD
   │  ├─ Send message
   │  └─ Close connection
   │
   └─ Return: True (success) or False (error)

5️⃣ USER INTERFACE
   ├─ Option A: GUI Application
   │  ├─ Run: python app_tkinter.py
   │  ├─ Dashboard Tab
   │  │  ├─ Shows both dam data in table
   │  │  ├─ Shows calculated means
   │  │  └─ "📧 Send Report Email" button
   │  ├─ Predictions Tab (forecast rainfall)
   │  └─ Analysis Tab (detailed info)
   │
   └─ Option B: CLI Tool
      ├─ Run: python test_email.py
      ├─ Fetches data
      ├─ Shows means
      └─ Sends email automatically

```

---

## 📊 Data Structure

```
INPUT DATA (From Websites)
┌──────────────────┐
│  Aji-1 Dam       │
├──────────────────┤
│ area: 6.59 km²   │
│ gross: 29.09 Mm³ │
│ effective: 28.50 │
└──────────────────┘

┌──────────────────┐
│  Machchhu Dam    │
├──────────────────┤
│ area: 12.00 km²  │
│ gross: 72.74 Mm³ │
│ effective: 70.80 │
└──────────────────┘
           │
           ▼
    CALCULATED MEANS
┌──────────────────┐
│  Mean Values     │
├──────────────────┤
│ area: 9.29 km²   │
│ gross: 50.91 Mm³ │
│ effective: 49.65 │
└──────────────────┘
           │
           ▼
    EMAIL OUTPUT
┌─────────────────────────┐
│ WATER RESOURCE REPORT    │
│ • Aji-1 data            │
│ • Machchhu data         │
│ • Calculated means      │
│ • Timestamp             │
│                         │
│ Recipient:              │
│ admin@company.com       │
└─────────────────────────┘
```

---

## 🔌 Module Dependencies

```
app_tkinter.py (GUI)
├─ imports: data_fetcher
├─ imports: alert_service (calculate_mean, check_and_alert, send_means_report)
├─ imports: threading
└─ imports: tkinter

test_email.py (CLI)
├─ imports: data_fetcher
├─ imports: alert_service
└─ imports: sys

alert_service.py (Core Logic)
├─ imports: smtplib
├─ imports: socket
├─ imports: email.mime
├─ imports: datetime
└─ imports: config (EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER)

data_fetcher.py (Data Collection)
├─ imports: requests
└─ imports: beautifulsoup4

config.py (Configuration)
├─ EMAIL_SENDER
├─ EMAIL_PASSWORD
├─ EMAIL_RECEIVER
├─ THRESHOLD_RATIO
└─ SMTP_TIMEOUT
```

---

## 🔐 Gmail Security Flow

```
USER CREDENTIALS (config.py)
├─ EMAIL_SENDER: your.email@gmail.com
└─ EMAIL_PASSWORD: 16-char app password (not regular password!)

AUTHENTICATION
├─ Connect to: smtp.gmail.com:587
├─ Enable TLS: starttls()
├─ Login: server.login(EMAIL_SENDER, EMAIL_PASSWORD)
└─ Send: server.send_message(msg)

PERMISSIONS
├─ 2-Factor Authentication: ✓ ENABLED
├─ Gmail App Password: ✓ CONFIGURED
└─ Connection: ✓ ENCRYPTED (TLS)
```

---

## 📈 Data Flow Sequence

```
┌─────────────────────────────────────────────────────────┐
│                    USER INITIATES                        │
│          "Click Send Report Email Button"               │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
        ┌──────────────────────────────┐
        │  Load Dashboard Data         │
        │  (if not already loaded)     │
        └──────────────┬───────────────┘
                       │
        ┌──────────────▼───────────────┐
        │ Fetch Aji-1 Dam Data         │
        │ - Area: 6.59 km²             │
        │ - Gross: 29.09 Mm³           │
        │ - Effective: 28.50 Mm³       │
        └──────────────┬───────────────┘
                       │
        ┌──────────────▼───────────────┐
        │ Fetch Machchhu Dam Data      │
        │ - Area: 12.00 km²            │
        │ - Gross: 72.74 Mm³           │
        │ - Effective: 70.80 Mm³       │
        └──────────────┬───────────────┘
                       │
        ┌──────────────▼───────────────┐
        │ Calculate Means              │
        │ - Area: 9.29 km²             │
        │ - Gross: 50.91 Mm³           │
        │ - Effective: 49.65 Mm³       │
        └──────────────┬───────────────┘
                       │
        ┌──────────────▼───────────────┐
        │ Format Email Message         │
        │ - Include all dam data       │
        │ - Include calculated means  │
        │ - Add timestamp             │
        │ - Professional formatting   │
        └──────────────┬───────────────┘
                       │
        ┌──────────────▼───────────────┐
        │ Connect to Gmail SMTP        │
        │ - Server: smtp.gmail.com:587 │
        │ - TLS: Enabled              │
        │ - Login: Authenticate       │
        └──────────────┬───────────────┘
                       │
        ┌──────────────▼───────────────┐
        │ Send Email                   │
        │ To: EMAIL_RECEIVER           │
        │ From: EMAIL_SENDER           │
        └──────────────┬───────────────┘
                       │
                       ▼
        ┌──────────────────────────────┐
        │ Show Result to User          │
        │ ✓ Success Message            │
        │ ✗ Error Message              │
        └──────────────────────────────┘
```

---

## 🎯 Key Calculation

```
MEAN CALCULATION FORMULA:

For each metric (Area, Gross, Effective):

    Mean Value = (Aji-1 Value + Machchhu Value) / 2

EXAMPLE:
    Mean Area = (6.59 + 12.00) / 2 = 18.59 / 2 = 9.295 ≈ 9.29 km²
    Mean Gross = (29.09 + 72.74) / 2 = 101.83 / 2 = 50.915 ≈ 50.91 Mm³
    Mean Effective = (28.50 + 70.80) / 2 = 99.30 / 2 = 49.65 Mm³
```

---

## 📝 Configuration Points

```
config.py

EMAIL_SENDER = "your.email@gmail.com"
├─ Your Gmail address
├─ Must have 2-Factor Auth enabled
└─ Used to send emails

EMAIL_PASSWORD = "abcdefghijklmnop"
├─ 16-character Gmail App Password
├─ NOT your regular Gmail password
├─ Get from: myaccount.google.com/apppasswords
└─ Never share this!

EMAIL_RECEIVER = "admin@company.com"
├─ Who receives the water resource reports
├─ Can be any email address
└─ Gets means data + all dam info

THRESHOLD_RATIO = 0.5
├─ Used for alert system
├─ Alert triggers when current < mean * 0.5
└─ Currently set to 50%

SMTP_TIMEOUT = 8
├─ Gmail connection timeout in seconds
├─ Adjust if experiencing timeouts
└─ Default: 8 seconds
```

---

## 🚦 Status Indicators

```
✓ GREEN: All systems operational
  - Data fetched successfully
  - Means calculated correctly
  - Email sent successfully

⚠ YELLOW: Warning (non-critical)
  - Data delayed but available
  - Email not sent (will retry)
  - Some features unavailable

✗ RED: Error (needs attention)
  - Invalid credentials
  - Network timeout
  - Email sending failed
  - Data fetch failed
```

---

## 📱 User Interactions

### GUI Path:
```
1. python app_tkinter.py
2. GUI window opens
3. Click "Refresh Data"
   ↓ (Fetches live data)
4. Dashboard shows means
5. Click "📧 Send Report Email"
   ↓ (Calculates & sends)
6. Notification: Success/Error
```

### CLI Path:
```
1. python test_email.py
2. Automatically:
   - Fetches data
   - Calculates means
   - Shows results
   - Sends email
3. Console output shows status
```

---

Created: 2026-01-28
Version: 1.0
Status: Complete & Tested
