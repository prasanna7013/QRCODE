from flask import Flask, render_template, jsonify, request
import os
import socket
import json
from datetime import datetime
import qrcode
from io import BytesIO
import base64

app = Flask(__name__, template_folder='templates')

# Personal data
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

def generate_qr_from_data(data):
    """Generate QR code from personal data"""
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(json.dumps(data))
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        buffered = BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        
        return f"data:image/png;base64,{img_str}"
    except Exception as e:
        print(f"Error generating QR: {e}")
        return None

@app.route('/')
def profile():
    try:
        # Generate QR code
        qr_code = generate_qr_from_data(personal_data)
        
        # Try to load image
        image_base64 = None
        image_path = r"C:\Users\Prassu\Downloads\OneDrive\Pictures\pic 1.jpg"
        
        if os.path.exists(image_path):
            from PIL import Image
            with open(image_path, 'rb') as img_file:
                image_base64 = base64.b64encode(img_file.read()).decode()
            print(f"✓ Image loaded successfully")
        else:
            print(f"⚠ Image not found: {image_path}")
        
        return render_template('profile.html', data=personal_data, image_base64=image_base64, qr_code=qr_code)
    except Exception as e:
        print(f"Error in profile route: {e}")
        return f"<h1>Error Loading Profile</h1><p>{str(e)}</p>", 500

@app.route('/scanner')
def scanner():
    """QR Code scanner page"""
    try:
        return render_template('qr_scanner.html')
    except Exception as e:
        print(f"Error loading scanner: {e}")
        return f"<h1>Error Loading Scanner</h1><p>{str(e)}</p>", 500

@app.route('/api/get-qr-data')
def get_qr_data():
    """API to retrieve personal data"""
    try:
        return jsonify({
            'status': 'success',
            'data': personal_data
        }), 200
    except Exception as e:
        print(f"Error getting QR data: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.errorhandler(404)
def page_not_found(e):
    return render_template('profile.html', data=personal_data, image_base64=None, qr_code=generate_qr_from_data(personal_data))

@app.errorhandler(500)
def internal_error(e):
    return f"<h1>Server error</h1><p>{str(e)}</p>", 500

if __name__ == '__main__':
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
        print("\n" + "="*60)
        print("🚀 QR Profile Server Starting...")
        print("="*60)
        print(f"📱 Open on phone: http://{ip_address}:4000")
        print(f"💻 Open on computer: http://localhost:4000")
        print("="*60 + "\n")
        app.run(debug=False, host='0.0.0.0', port=4000, use_reloader=False, threaded=True)
    except Exception as e:
        print(f"Error starting server: {e}")