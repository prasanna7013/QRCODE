# QR Code Generator & Scanner

A Flask-based web application that generates QR codes containing personal profile data and provides a QR code scanner to read and display profile information.

## Features

- **QR Code Generation**: Generate QR codes from personal profile data (name, contact, location, social media links, etc.)
- **Profile Display**: Beautiful profile page with personal information and embedded QR code
- **QR Code Scanner**: Scan QR codes using your device camera to view profile information
- **VCard Support**: QR codes support VCard format for easy contact import
- **Responsive Design**: Works on desktop and mobile devices
- **Map Integration**: Leaflet-based maps for location display
- **Auto IP Detection**: Automatically detects local IP address for network access

## Project Structure

```
QRCODE/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── qr_generator.py        # QR code generation utilities
│   ├── qr.py                  # Additional QR code logic
│   ├── app_new.py             # Alternative app version
│   └── templates/
│       ├── profile.html       # Profile display page
│       └── qr_scanner.html    # QR code scanner page
├── UI/
│   └── js/                    # Frontend JavaScript files
├── README.md                  # This file
└── __pycache__/               # Python cache files
```

## Requirements

- Python 3.7+
- Flask
- qrcode
- Python Imaging Library (PIL)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd QRCODE
```

2. Install dependencies:
```bash
pip install flask qrcode[pil]
```

3. Configure personal data in `backend/app.py`:
   - Update the `personal_data` dictionary with your information
   - Modify name, phone, email, location, and social media links

## Usage

1. Run the Flask application:
```bash
cd backend
python app.py
```

2. The application will be available at:
   - `http://localhost:4000` (or your local IP address)

3. Access the profile page to view your QR code
4. Use the QR scanner to scan codes and view profile information

## Key Features

### Profile Page
- Displays personal information in an attractive card layout
- Shows generated QR code
- Includes location map
- Links to social media profiles

### QR Scanner
- Real-time camera access for scanning
- Decodes QR code data
- Displays scanned profile information
- Works on mobile and desktop browsers

### QR Code Generation
- Supports multiple formats:
  - Direct profile link
  - VCard format (for contact import)
  - Detailed text format with emojis

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, JavaScript
- **QR Generation**: qrcode library
- **Maps**: Leaflet.js
- **Styling**: Custom CSS with gradients and animations

## Configuration

Edit `backend/app.py` to customize:
- Personal information (name, contact details, etc.)
- Server port (default: 4000)
- QR code parameters (version, error correction level, etc.)

## Network Access

The application automatically detects your local IP address and can be accessed from other devices on the same network:
```
http://<your-local-ip>:4000
```

## License

Not specified - please add a license file if needed.

## Author

Prasanna Gantlana
- Phone: +91 7013303015
- Email: prasanna@example.com
- GitHub: https://github.com/prasannadreams333-crypto
- LinkedIn: https://www.linkedin.com/in/Prasanna Gantlana
