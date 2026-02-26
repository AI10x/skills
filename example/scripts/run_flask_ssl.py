import ssl
from app import app

# Path to your SSL certificates (update with your actual domain)
# Usually found in /etc/letsencrypt/live/yourdomain.com/
CERT_PATH = '/etc/letsencrypt/live/yourdomain.com/fullchain.pem'
KEY_PATH = '/etc/letsencrypt/live/yourdomain.com/privkey.pem'

if __name__ == '__main__':
    try:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(CERT_PATH, KEY_PATH)
        
        print("Starting Flask app with SSL...")
        app.run(host='0.0.0.0', port=443, ssl_context=context)
    except FileNotFoundError:
        print(f"SSL certificates not found at {CERT_PATH} or {KEY_PATH}")
        print("Falling back to HTTP on port 5000 for development...")
        app.run(host='0.0.0.0', port=5000)
