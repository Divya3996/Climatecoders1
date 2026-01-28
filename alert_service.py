import smtplib
import socket
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from config import EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER, THRESHOLD_RATIO, SMTP_TIMEOUT

EMAIL_SENT = False

def calculate_mean(a, b):
    return {
        "area": (a["area"] + b["area"]) / 2,
        "gross": (a["gross"] + b["gross"]) / 2,
        "effective": (a["effective"] + b["effective"]) / 2
    }

def send_email_safe(subject, message_body):
    """Send email with proper error handling"""
    try:
        # Set timeout
        socket.setdefaulttimeout(SMTP_TIMEOUT)

        # Create message
        msg = MIMEMultipart('alternative')
        msg["Subject"] = subject
        msg["From"] = EMAIL_SENDER
        msg["To"] = EMAIL_RECEIVER

        # Attach HTML and plain text parts
        text_part = MIMEText(message_body, 'plain')
        msg.attach(text_part)

        # Send email
        with smtplib.SMTP("smtp.gmail.com", 587, timeout=SMTP_TIMEOUT) as server:
            server.starttls()
            server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            server.send_message(msg)

        print(f"✓ Email sent successfully to {EMAIL_RECEIVER}")
        return True

    except smtplib.SMTPAuthenticationError:
        print("✗ Email Error: Invalid email credentials. Check config.py")
        return False
    except smtplib.SMTPException as e:
        print(f"✗ Email Error: SMTP failed - {str(e)}")
        return False
    except Exception as e:
        print(f"✗ Email Error: {str(e)}")
        return False

def send_means_report(aji, machchhu, mean_vals):
    """Send a detailed email report with dam means data"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    message_body = f"""
WATER RESOURCE MANAGEMENT REPORT
Generated: {timestamp}

═══════════════════════════════════════════════════════════════

AJI-1 DAM (RAJKOT) DATA:
─────────────────────────────────────────────────────────────
  • Area at Full Reservoir:        {aji['area']:.2f} km²
  • Gross Storage Capacity:        {aji['gross']:.2f} Mm³
  • Effective Storage Capacity:    {aji['effective']:.2f} Mm³

MACHCHHU DAM DATA:
─────────────────────────────────────────────────────────────
  • Area at Full Reservoir:        {machchhu['area']:.2f} km²
  • Gross Storage Capacity:        {machchhu['gross']:.2f} Mm³
  • Effective Storage Capacity:    {machchhu['effective']:.2f} Mm³

MEAN VALUES (BOTH DAMS):
═════════════════════════════════════════════════════════════════
  ★ Mean Area:                     {mean_vals['area']:.2f} km²
  ★ Mean Gross Storage:            {mean_vals['gross']:.2f} Mm³
  ★ Mean Effective Storage:        {mean_vals['effective']:.2f} Mm³

═══════════════════════════════════════════════════════════════

This is an automated report from the AI-Driven Water Resource 
Monitoring System for the Saurashtra Region, Gujarat.

For more information, visit the dashboard.

Best regards,
Drought Resilience & Water Security System
"""

    subject = f"📊 Water Resource Report - {timestamp.split()[0]}"
    return send_email_safe(subject, message_body)

def check_and_alert(aji, machchhu, mean_vals, current_vals):
    """Check water levels and send alert if below threshold"""
    global EMAIL_SENT

    if EMAIL_SENT:
        return "ALREADY_SENT"

    for key in mean_vals:
        if current_vals[key] <= mean_vals[key] * THRESHOLD_RATIO:

            body = f"""
🚨 DROUGHT ALERT – BELOW 50% THRESHOLD 🚨
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

═════════════════════════════════════════════════════════

CRITICAL DATA:

Aji-1 Dam (Rajkot):
  • Area: {aji['area']:.2f} km²
  • Gross Storage: {aji['gross']:.2f} Mm³
  • Effective Storage: {aji['effective']:.2f} Mm³

Machchhu Dam:
  • Area: {machchhu['area']:.2f} km²
  • Gross Storage: {machchhu['gross']:.2f} Mm³
  • Effective Storage: {machchhu['effective']:.2f} Mm³

MEAN VALUES:
  • Mean Area: {mean_vals['area']:.2f} km²
  • Mean Gross Storage: {mean_vals['gross']:.2f} Mm³
  • Mean Effective Storage: {mean_vals['effective']:.2f} Mm³

CURRENT STATUS:
  • Current Area: {current_vals['area']:.2f} km²
  • Current Gross Storage: {current_vals['gross']:.2f} Mm³
  • Current Effective Storage: {current_vals['effective']:.2f} Mm³

⚠️ At least one metric is below 50% of mean values!
Immediate action may be required.

═════════════════════════════════════════════════════════
System: AI-Driven Water Resource Monitoring
Region: Saurashtra, Gujarat
"""

            email_ok = send_email_safe("🚨 DROUGHT ALERT – Water Below 50%", body)
            EMAIL_SENT = True

            return "ALERT_SENT" if email_ok else "ALERT_EMAIL_FAILED"

    return "NORMAL"
