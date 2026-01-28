import qrcode
import os
import socket

# Get local IP address
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)

# Profile URL
profile_url = f"http://{ip_address}:4000"

# Personal data (same as in app.py)
personal_data = {
    "name": "Prasanna",
    "age": 21,
    "contact": "your_email@example.com",
    "location": "chilakapalem",
    "phone": "+91 7013303015",
    "email": "prasanna@example.com",
    "linkedin": "https://www.linkedin.com/in/Prasanna Gantlana",
    "github": "https://github.com/prasannadreams333-crypto"
}

# Create VCard format data
vcard_data = f"""BEGIN:VCARD
VERSION:3.0
FN:{personal_data['name']}
TEL:{personal_data['phone']}
EMAIL:{personal_data['email']}
NOTE:Age: {personal_data['age']}, Location: {personal_data['location']}
URL:{profile_url}
END:VCARD"""

# Create detailed text format
detailed_text = f"""
👤 {personal_data['name']} (Age: {personal_data['age']})
📱 {personal_data['phone']}
📧 {personal_data['email']}
📍 {personal_data['location']}
🔗 {profile_url}
"""

print("="*70)
print("🎯 QR CODE GENERATOR - Personal Profile Data")
print("="*70)

# Generate QR Code 1: Direct Profile Link (Simple)
qr1 = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr1.add_data(profile_url)
qr1.make(fit=True)
qr1_img = qr1.make_image(fill_color="black", back_color="white")
qr1_path = os.path.join(os.path.dirname(__file__), "profile_qr_code.png")
qr1_img.save(qr1_path)
print(f"\n✅ QR Code 1 (Profile Link) generated!")
print(f"   📍 URL: {profile_url}")
print(f"   💾 File: {qr1_path}")

# Generate QR Code 2: VCard (Contact Format)
qr2 = qrcode.QRCode(
    version=2,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr2.add_data(vcard_data)
qr2.make(fit=True)
qr2_img = qr2.make_image(fill_color="black", back_color="white")
qr2_path = os.path.join(os.path.dirname(__file__), "contact_qr_code.png")
qr2_img.save(qr2_path)
print(f"\n✅ QR Code 2 (Contact/VCard) generated!")
print(f"   📇 Format: VCard (Add to contacts)")
print(f"   💾 File: {qr2_path}")

# Generate QR Code 3: Detailed Text
qr3 = qrcode.QRCode(
    version=2,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr3.add_data(detailed_text)
qr3.make(fit=True)
qr3_img = qr3.make_image(fill_color="black", back_color="white")
qr3_path = os.path.join(os.path.dirname(__file__), "details_qr_code.png")
qr3_img.save(qr3_path)
print(f"\n✅ QR Code 3 (Detailed Text) generated!")
print(f"   📝 Contains: All personal details")
print(f"   💾 File: {qr3_path}")

print("\n" + "="*70)
print("📋 PERSONAL DATA INCLUDED:")
print("="*70)
print(f"Name:     {personal_data['name']}")
print(f"Age:      {personal_data['age']} years")
print(f"Phone:    {personal_data['phone']}")
print(f"Email:    {personal_data['email']}")
print(f"LinkedIn: {personal_data['linkedin']}")
print(f"GitHub:   {personal_data['github']}")
print("="*70)
print("\n🎯 HOW TO USE:")
print("   1. Start Flask server: python app.py")
print("   2. Scan profile_qr_code.png → Opens profile page")
print("   3. Scan contact_qr_code.png → Add to contacts")
print("   4. Scan details_qr_code.png → Shows all details")
print("="*70 + "\n")
