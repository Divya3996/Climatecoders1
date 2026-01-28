# Quick Start Guide - Email Reporting System

## 🚀 Quick Setup (5 minutes)

### Step 1: Get Gmail App Password
```
1. Go to https://myaccount.google.com/apppasswords
2. Select: Mail → Windows Computer
3. Copy the 16-character password
```

### Step 2: Update config.py
```python
EMAIL_SENDER = "your.email@gmail.com"        # Your Gmail
EMAIL_PASSWORD = "abcdefghijklmnop"          # 16-char app password
EMAIL_RECEIVER = "recipient@example.com"     # Who gets the email
```

### Step 3: Test It
```bash
python test_email.py
```

✓ You should see mean values and "Email sent successfully!"

---

## 📊 What Gets Calculated & Sent

### Data Collected
```
AJI-1 DAM                    MACHCHHU DAM
├─ Area: 6.59 km²           ├─ Area: 12.00 km²
├─ Gross: 29.09 Mm³         ├─ Gross: 72.74 Mm³
└─ Effective: 28.50 Mm³     └─ Effective: 70.80 Mm³
```

### Means Calculated
```
AVERAGE OF BOTH DAMS:
├─ Mean Area: (6.59 + 12.00) / 2 = 9.29 km²
├─ Mean Gross: (29.09 + 72.74) / 2 = 50.91 Mm³
└─ Mean Effective: (28.50 + 70.80) / 2 = 49.65 Mm³
```

### Email Sent To
```
📧 EMAIL_RECEIVER@example.com
   Subject: "📊 Water Resource Report - 2026-01-28"
   Content: All dam data + means + timestamp
```

---

## 🖥️ Using the GUI

### Run Application
```bash
python app_tkinter.py
```

### Send Email from GUI
```
1. Click "Dashboard" tab
2. Click "Refresh Data" (fetches live data)
3. Click "📧 Send Report Email" (sends report)
4. See success/error message
```

---

## 📋 Email Content Example

```
WATER RESOURCE MANAGEMENT REPORT
Generated: 2026-01-28 14:30:45

═══════════════════════════════════════════════════════════════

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

═══════════════════════════════════════════════════════════════
```

---

## ✅ Verification Checklist

After setup, verify:

- [ ] config.py has valid Gmail credentials
- [ ] Gmail 2-Factor Authentication is enabled
- [ ] Using Gmail App Password (16 characters)
- [ ] No spaces in the password
- [ ] EMAIL_RECEIVER is a valid email address
- [ ] Internet connection is working

---

## 🔧 Troubleshooting

### Problem: "Invalid email credentials"
**Solution:**
- Use Gmail App Password (not regular password)
- Remove any spaces from password
- Enable 2-Factor Authentication on Gmail

### Problem: "timed out"
**Solution:**
- Check internet connection
- Try again later (Gmail might be temporarily blocked)
- Check firewall/antivirus settings

### Problem: Email not received
**Solution:**
- Check spam folder
- Verify EMAIL_RECEIVER is correct
- Check EMAIL_SENDER is a valid Gmail account
- Review console output for errors

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `app_tkinter.py` | GUI application with email button |
| `test_email.py` | Test script (one command to send email) |
| `alert_service.py` | Email & calculation functions |
| `data_fetcher.py` | Fetches dam data from websites |
| `config.py` | **← UPDATE THIS with your email** |

---

## 🎯 Functions You Can Use

### In Python Code:
```python
from alert_service import calculate_mean, send_means_report

# Get means from dam data
means = calculate_mean(aji_data, machchhu_data)

# Send report email
success = send_means_report(aji_data, machchhu_data, means)
```

### Command Line:
```bash
python test_email.py
```

---

## 📞 Support

**All errors are printed to console.** Check output for:
- ✓ Email sent successfully!
- ✗ Invalid email credentials
- ✗ SMTP failed
- ✗ timed out

See `EMAIL_SETUP.md` for detailed help.
