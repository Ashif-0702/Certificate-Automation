import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import smtplib
from email.message import EmailMessage
import os

# ---------- CONFIGURATION ----------
EXCEL_FILE = "Certificate Automation.xlsx"   # Your Excel file
CERTIFICATE_TEMPLATE = "certificate_template.png"  # Your blank certificate template
OUTPUT_FOLDER = "certificates"     # Folder to save generated certificates
FONT_PATH = "times.ttf"            # Change this to your preferred .ttf font
FONT_SIZE = 270                    # Starting font size

# Text box (coordinates you provided)
X1, Y1, X2, Y2 = 1400,2757, 3008, 2655   # right, top, left, bottom

# Email settings
SENDER_EMAIL = "your email"
SENDER_PASSWORD = "your app password"    # Gmail App Password
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SUBJECT = "🎉 Congratulations! Here’s Your Certificate of Achievement"
BODY = """Dear {name},

 Greetings from the Organizing Team 🚀!

We are delighted to present you with your official **Certificate of Participation**
in recognition of your valuable involvement. Your enthusiasm and contribution
helped make this event truly successful. 

Please find your certificate attached to this email.  
We hope it serves as a reminder of your achievement and inspires you
to continue participating in more wonderful opportunities ahead.

  Thank you 🙏 once again for being a part of our journey.  
We look forward to seeing you again in future events.

Warm regards,  
  Organizing Committee ✨
"""

# ---------- CREATE CERTIFICATE ----------
def generate_certificate(name, output_path):
    img = Image.open(CERTIFICATE_TEMPLATE).convert("RGB")
    draw = ImageDraw.Draw(img)

    # Box dimensions
    box_width = X1 - X2
    box_height = Y2 - Y1

    # Start with large font
    font_size = FONT_SIZE
    font = ImageFont.truetype(FONT_PATH, font_size)

    text_width = draw.textlength(name, font=font)
    text_height = font_size

    # Adjust font to fit inside box
    while (text_width > box_width or text_height > box_height) and font_size > 200:
        font_size -= 6
        font = ImageFont.truetype(FONT_PATH, font_size)
        text_width = draw.textlength(name, font=font)
        text_height = font_size

    # Center text inside the box
    x_position = X2 + (box_width - text_width) / 2
    y_position = Y1 + (box_height - text_height) / 2

    # Add name in black
    draw.text((x_position, y_position), name, font=font, fill="black")

    # Save as universal A4 PDF
    img.save(output_path, "PDF")

# ---------- SEND EMAIL ----------
def send_email(receiver_email, name, attachment_path):
    msg = EmailMessage()
    msg["Subject"] = SUBJECT
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email
    msg.set_content(BODY.format(name=name))

    with open(attachment_path, "rb") as f:
        file_data = f.read()
        file_name = os.path.basename(attachment_path)

    msg.add_attachment(file_data, maintype="application", subtype="pdf", filename=file_name)

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        print(f"📧 Email sent to {receiver_email}")
    except Exception as e:
        print(f"❌ Failed to send email to {receiver_email}: {e}")

# ---------- MAIN ----------
def main():
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    df = pd.read_excel(EXCEL_FILE)
    print("Excel Columns Detected:", df.columns.tolist())

    if "Name" not in df.columns or "Email" not in df.columns:
        print("❌ ERROR: Excel must have 'Name' and 'Email' columns")
        return

    for i, row in df.iterrows():
        name = str(row["Name"]).strip()
        email = str(row["Email"]).strip()

        if not name or not email:
            print(f"Skipping row {i+1}: Missing Name or Email")
            continue

        cert_filename = os.path.join(OUTPUT_FOLDER, f"{name}.pdf")
        generate_certificate(name, cert_filename)
        print(f"✅ Certificate created for {name}")

        send_email(email, name, cert_filename)

if __name__ == "__main__":
    main()
