"""
This script runs the application using a development server.
It contains the definition of routes and views for the application.
"""
from flask import Flask, render_template, request
app = Flask(__name__)
from OpenSSL import crypto

# Make the WSGI interface available at the top level so wfastcgi can get it.
wsgi_app = app.wsgi_app

def generate_self_signed_cert(cert_file='ssl_cert.pem', key_file='ssl_key.pem'):
    # Create a key pair
    key = crypto.PKey()
    key.generate_key(crypto.TYPE_RSA, 2048)

    # Create a self-signed certificate
    cert = crypto.X509()
    cert.get_subject().CN = "localhost"
    cert.set_serial_number(1000)
    cert.gmtime_adj_notBefore(0)
    cert.gmtime_adj_notAfter(315360000)  # 10 years
    cert.set_issuer(cert.get_subject())
    cert.set_pubkey(key)
    cert.sign(key, 'sha256')
    # Save the private key and certificate to files
    with open(key_file, 'wb') as key_file_out:
        key_file_out.write(crypto.dump_privatekey(crypto.FILETYPE_PEM, key))

    with open(cert_file, 'wb') as cert_file_out:
        cert_file_out.write(crypto.dump_certificate(crypto.FILETYPE_PEM, cert))

    print(f"Self-signed certificate generated: {cert_file}")
    print(f"Private key generated: {key_file}")

# Call the function to generate the cert and key



@app.route('/home')
def hello():
    """Renders a sample page."""
    return "Hello World!"
@app.route('/')
def home():
    return render_template('home.html')

if __name__ == '__main__':
    generate_self_signed_cert()
    import os
    HOST = os.environ.get('SERVER_HOST', 'localhost')
    try:
        PORT = int(os.environ.get('SERVER_PORT', '5555'))
    except ValueError:
        PORT = 5555
    app.run(HOST, PORT, ssl_context=('ssl_cert.pem', 'ssl_key.pem'))
