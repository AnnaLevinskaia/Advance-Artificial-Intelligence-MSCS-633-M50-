"""
Biox Systems - QR Code Generator
This script generates a QR code from a predefined URL.
"""

import qrcode

# URL to encode in the QR code
url = "https://github.com/AnnaLevinskaia/Advance-Artificial-Intelligence-MSCS-633-M50-.git"

# Create QR code
qr = qrcode.make(url)

# Save QR code as an image
qr.save("biox_qr_code.png")

print("QR code generated successfully.")
