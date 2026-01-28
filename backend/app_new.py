from flask import Flask, render_template, jsonify, request, session
import os
import socket
import json
from datetime import datetime
import uuid
import qrcode
from io import BytesIO
import base64
from PIL import Image

app = Flask(__name__, template_folder='templates')
app.secret_key = 'qr-server-secret-key-change-in-production'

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

# Store QR connection tokens
connection_tokens = {}

def get_photo_base64():
    """Load and encode image as base64"""
    try:
        img = Image.open(r"C:\Users\Prassu\Downloads\OneDrive\Pictures\pic 1.jpg")
        img.thumbnail((300, 300))
        img_io = BytesIO()
        img.save(img_io, 'PNG')
        img_io.seek(0)
        return base64.b64encode(img_io.getvalue()).decode()
    except:
        return None

@app.route('/')
def home():
    """Home page with QR generation option"""
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
        return render_template('profile.html', server_ip=ip_address)
    except Exception as e:
        return f"<h1>Error</h1><p>{str(e)}</p>", 500

@app.route('/generate')
def generate_qr_page():
    """QR Code generator page"""
    return render_template('qr_generator_page.html')

@app.route('/scanner')
def scanner_page():
    """QR Code scanner page"""
    return render_template('qr_scanner.html')

@app.route('/profile')
def profile():
    """Display personal profile"""
    try:
        image_base64 = get_photo_base64()
        return render_template('profile.html', data=personal_data, image_base64=image_base64)
    except Exception as e:
        print(f"Error in profile route: {e}")
        return f"<h1>Error Loading Profile</h1><p>{str(e)}</p>", 500

@app.route('/api/generate-qr', methods=['POST'])
def generate_qr():
    """Generate a new QR code with unique token"""
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
        
        # Generate unique token
        token = str(uuid.uuid4())
        
        # Store token with data
        connection_tokens[token] = {
            'created': datetime.now().isoformat(),
            'data': personal_data.copy(),
            'used': False
        }
        
        # Create connection URL pointing to scanner
        connection_url = f"http://{ip_address}:4000/scanner?token={token}"
        
        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(connection_url)
        qr.make(fit=True)
        
        # Convert to image
        qr_img = qr.make_image(fill_color="black", back_color="white")
        
        # Convert to base64
        buffer = BytesIO()
        qr_img.save(buffer, format='PNG')
        buffer.seek(0)
        qr_base64 = base64.b64encode(buffer.getvalue()).decode()
        
        print(f"✓ QR Code generated with token: {token}")
        print(f"✓ Connection URL: {connection_url}")
        
        return jsonify({
            'status': 'success',
            'qr_code': qr_base64,
            'qr_url': f"data:image/png;base64,{qr_base64}",
            'token': token,
            'connection_url': connection_url,
            'server_ip': ip_address
        }), 200
    except Exception as e:
        print(f"Error generating QR: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/get-qr-data', methods=['GET'])
def get_qr_data():
    """Get data for a scanned QR code"""
    try:
        token = request.args.get('token')
        
        if not token or token not in connection_tokens:
            return jsonify({'status': 'error', 'message': 'Invalid or expired token'}), 400
        
        token_data = connection_tokens[token]
        token_data['used'] = True
        token_data['scanned_at'] = datetime.now().isoformat()
        
        print(f"✓ QR Data retrieved for token: {token}")
        print(f"✓ Data: {token_data['data']}")
        
        return jsonify({
            'status': 'success',
            'data': token_data['data'],
            'token': token,
            'created': token_data['created']
        }), 200
    except Exception as e:
        print(f"Error retrieving QR data: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/location', methods=['POST'])
def save_location():
    """Receives user's location from browser"""
    try:
        data = request.json
        latitude = data.get('latitude')
        longitude = data.get('longitude')
        accuracy = data.get('accuracy')
        
        print(f"✓ Location received: Lat={latitude}, Lon={longitude}, Accuracy={accuracy}m")
        
        return jsonify({'status': 'success', 'message': 'Location saved'}), 200
    except Exception as e:
        print(f"Error saving location: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.errorhandler(404)
def page_not_found(e):
    return "<h1>Page not found</h1>", 404

@app.errorhandler(500)
def internal_error(e):
    return f"<h1>Server error</h1><p>{str(e)}</p>", 500

if __name__ == '__main__':
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
        print("\n" + "="*60)
        print("🚀 QR Code Server Starting...")
        print("="*60)
        print(f"📱 Scan from phone: http://{ip_address}:4000/generate")
        print(f"💻 Open on computer: http://localhost:4000")
        print("="*60 + "\n")
        app.run(debug=False, host='0.0.0.0', port=4000, use_reloader=False, threaded=True)
    except Exception as e:
        print(f"Error starting server: {e}")
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    print(f"\nServer running at http://{ip}:4000\n")
    app.run(host='0.0.0.0', port=4000, debug=False)