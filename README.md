## URL QR Code Generator

> Generate styled QR codes from URLs easily 

Convert any URL to a QR code for easy scanning and sharing.

### Features

-  Generate styled QR codes from any URL
-  Clean, professional output
-  Simple one-command setup and execution

### Getting Started

1. Clone the repository
```bash
git clone git@github.com:Esturban/url-qrcode-generator.git
cd url-qrcode-generator
```

2. Create and activate virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Generate your QR code
```bash
python generate_url_qr.py
```

### Usage

Edit `generate_url_qr.py` and change the URL in the `__main__` section:

```python
if __name__ == "__main__":
    url = "https://your-url-here.com"
    create_qr_from_url(url)
```

Then run:
```bash
python generate_url_qr.py
```

Your QR code will be saved in the `output/` directory with a timestamp filename.

### Requirements

- Python 3.7+
- See `requirements.txt` for dependencies
