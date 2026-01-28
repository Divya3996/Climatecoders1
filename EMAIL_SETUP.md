# Water Resource Management System - Email Setup Guide

## Summary of Features

Your system now has complete mean calculation and email reporting:

### ✓ Data Fetching
- Fetches real-time data from Aji-1 Dam and Machchhu Dam
- **Output**: Area (km²), Gross Storage (Mm³), Effective Storage (Mm³)

### ✓ Mean Calculation
Automatically calculates mean values:
```
Mean = (Aji-1 value + Machchhu value) / 2
```

**Example Output:**
- Mean Area: 9.29 km²
- Mean Gross Storage: 50.91 Mm³
- Mean Effective Storage: 49.65 Mm³

### ✓ Email Reporting
Sends formatted reports with:
- Dam-specific data
- Calculated mean values
- Timestamp
- Professional formatting

---

## Email Setup (Gmail)

### Step 1: Enable 2-Factor Authentication
1. Go to https://myaccount.google.com
2. Click "Security" on the left
3. Enable "2-Step Verification"

### Step 2: Create App Password
1. Go to https://myaccount.google.com/apppasswords
2. Select: "Mail" and "Windows Computer"
3. Google will generate a 16-character password
4. Copy it (remove spaces if any)

### Step 3: Update config.py
```python
EMAIL_SENDER = "your.email@gmail.com"
EMAIL_PASSWORD = "abcdefghijklmnop"  # 16-char app password
EMAIL_RECEIVER = "recipient@example.com"
```

### Step 4: Test Email
Run the test script:
```bash
python test_email.py
```

Expected output:
```
✓ Aji-1 Data: Area=6.59 km², Gross=29.09 Mm³, Effective=28.50 Mm³
✓ Machchhu Data: Area=12.00 km², Gross=72.74 Mm³, Effective=70.80 Mm³
✓ Mean Area: 9.29 km²
✓ Mean Gross Storage: 50.91 Mm³
✓ Mean Effective Storage: 49.65 Mm³
✓ Email sent successfully!
```

---

## Running the Application

### Option 1: GUI (Tkinter)
```bash
python app_tkinter.py
```

**Features:**
- Dashboard tab: View reservoir data and means
- "📧 Send Report Email" button to send means report
- Predictions tab: Input parameters and run predictions
- Analysis tab: View detailed dam information

### Option 2: Command Line Test
```bash
python test_email.py
```

This will:
1. Fetch Aji-1 Dam data
2. Fetch Machchhu Dam data
3. Calculate means
4. Send email report to EMAIL_RECEIVER

---

## Email Content

The report includes:

```
WATER RESOURCE MANAGEMENT REPORT
Generated: 2026-01-28 14:30:45

AJI-1 DAM (RAJKOT) DATA:
  • Area at Full Reservoir:        6.59 km²
  • Gross Storage Capacity:        29.09 Mm³
  • Effective Storage Capacity:    28.50 Mm³

MACHCHHU DAM DATA:
  • Area at Full Reservoir:        12.00 km²
  • Gross Storage Capacity:        72.74 Mm³
  • Effective Storage Capacity:    70.80 Mm³

MEAN VALUES (BOTH DAMS):
  ★ Mean Area:                     9.29 km²
  ★ Mean Gross Storage:            50.91 Mm³
  ★ Mean Effective Storage:        49.65 Mm³
```

---

## Troubleshooting

### Email Not Sending?

**Error: "Invalid email credentials"**
- Check EMAIL_PASSWORD is the 16-char app password (not your Gmail password)
- Remove any spaces in the password
- Make sure 2-Factor Authentication is enabled

**Error: "SMTP failed"**
- Check internet connection
- Verify EMAIL_SENDER is a valid Gmail address
- Verify EMAIL_RECEIVER is a valid email address

**Error: "timed out"**
- Check firewall settings
- Try using a different network
- Gmail SMTP might be blocked by your ISP

---

## Files

- `app_tkinter.py` - GUI application with email button
- `test_email.py` - Command-line test script
- `alert_service.py` - Handles calculations and email sending
- `data_fetcher.py` - Fetches dam data from web
- `config.py` - Configuration (set your email here)

---

## Functions Reference

### calculate_mean(aji_dict, machchhu_dict)
Returns dictionary with mean values for all metrics.

### send_means_report(aji_data, machchhu_data, mean_values)
Sends formatted report email. Returns True if successful.

### send_email_safe(subject, message_body)
Low-level email function. Handles SMTP connections and errors.
