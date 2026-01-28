#!/usr/bin/env python3
"""
Test script to fetch dam data, calculate means, and send email report
"""

from data_fetcher import fetch_dam_data
from alert_service import calculate_mean, send_means_report

# URLs
AJI_URL = "https://guj-nwrws.gujarat.gov.in/showpage.aspx?contentid=4133&lang=english"
MACHCHHU_URL = "https://guj-nwrws.gujarat.gov.in/showpage.aspx?contentid=1572&lang=English"

def main():
    print("=" * 60)
    print("Water Resource Data Fetcher & Email Reporter")
    print("=" * 60)
    
    # Fetch dam data
    print("\n📍 Fetching Aji-1 Dam data...")
    aji = fetch_dam_data(AJI_URL)
    print(f"✓ Aji-1 Data: Area={aji['area']:.2f} km², Gross={aji['gross']:.2f} Mm³, Effective={aji['effective']:.2f} Mm³")
    
    print("\n📍 Fetching Machchhu Dam data...")
    machchhu = fetch_dam_data(MACHCHHU_URL)
    print(f"✓ Machchhu Data: Area={machchhu['area']:.2f} km², Gross={machchhu['gross']:.2f} Mm³, Effective={machchhu['effective']:.2f} Mm³")
    
    # Calculate means
    print("\n📊 Calculating mean values...")
    mean_vals = calculate_mean(aji, machchhu)
    print(f"✓ Mean Area: {mean_vals['area']:.2f} km²")
    print(f"✓ Mean Gross Storage: {mean_vals['gross']:.2f} Mm³")
    print(f"✓ Mean Effective Storage: {mean_vals['effective']:.2f} Mm³")
    
    # Send email
    print("\n📧 Sending report email...")
    success = send_means_report(aji, machchhu, mean_vals)
    
    if success:
        print("\n✓ Email sent successfully!")
    else:
        print("\n✗ Email sending failed. Please check:")
        print("  1. config.py EMAIL_SENDER and EMAIL_PASSWORD are correct")
        print("  2. You're using Gmail App Password (not regular password)")
        print("  3. Internet connection is working")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
