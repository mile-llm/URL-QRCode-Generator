from qrcode_styled import QRCodeStyled
from PIL import Image
import io
import os
from datetime import datetime

def create_qr_from_url(url: str, output_directory: str = "output"):
    """Generate a styled QR code from a URL"""
    
    # Create output directory if it doesn't exist
    os.makedirs(output_directory, exist_ok=True)
    
    # Create QR code
    qr_object = QRCodeStyled()
    qr_object.add_data(url)
    qr_object.make(fit=True)
    
    # Generate styled image
    styled_img = qr_object.make_image(fill_color="black", back_color="white")
    
    # Convert to PIL Image
    temp_buffer = io.BytesIO()
    styled_img.save(temp_buffer)
    temp_buffer.seek(0)
    img = Image.open(temp_buffer).convert("RGBA")
    
    # Save the QR code
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"qrcode_url_{timestamp}.png"
    output_path = os.path.join(output_directory, filename)
    img.save(output_path)
    
    print(f"✓ QR code generated successfully!")
    print(f"✓ Saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    url = "https://mile-llm.github.io/BusinessCard-main/"
    create_qr_from_url(url)
