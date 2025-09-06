# 📜 Certificate Automation

This project automates the generation of certificates using participant data from an Excel file and a certificate template image. It can also be extended to send the certificates via email automatically.

---

## ✨ Features
- ✅ Reads participant names and emails from an Excel sheet (`Certificate Automation.xlsx`)
- ✅ Fills in names on the certificate template (`certificate_template.png`)
- ✅ Saves personalized certificates for each participant
- ✅ (Optional) Sends certificates via email

---

## 🛠️ Tech Stack
- **Python**
- **Pandas** → for handling Excel data
- **Pillow (PIL)** → for image editing
- **SMTP (smtplib)** → for sending emails

---

## 📂 Project Structure
```
📁 Certificate Automation
 ├── Certificate Automation.xlsx   # Excel sheet with names & emails
 ├── Certificate_Automation.py     # Main Python script
 ├── certificate_template.png      # Blank certificate template
 └── README.md                     # Project documentation
```

---

## ▶️ How to Run
1. **Clone the repository**
   ```bash
   git clone https://github.com/Ashif-0702/Certificate-Automation.git
   cd Certificate-Automation
   ```

2. **Install dependencies**
   ```bash
   pip install pandas pillow
   ```

3. **Update your details**
   - Open `Certificate_Automation.py`
   - Add your email credentials (for sending certificates)

4. **Run the script**
   ```bash
   python Certificate_Automation.py
   ```

---

## 📧 Email Configuration (Optional)
- Edit the script and add:
  - Your email address
  - App password (recommended instead of your actual password)
- The script will send certificates to each participant automatically.

---

## 🤝 Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you’d like to change.

---

## 📜 License
This project is open-source and available under the **MIT License**.
