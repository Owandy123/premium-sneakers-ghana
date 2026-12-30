PREMIUM SNEAKERS GHANA - LOCAL SETUP

1. Install Python 3.10 or newer.
2. Open this project folder in PyCharm.
3. Open the PyCharm Terminal.
4. Create a virtual environment (optional but recommended):
   py -m venv .venv
5. Activate it on Windows PowerShell:
   .venv\Scripts\Activate.ps1
6. Install packages:
   pip install -r requirements.txt
7. Run:
   py app.py
8. Open http://127.0.0.1:5000 in your browser.

IMPORTANT:
- The site requires an account/login before product pages and cart actions.
- Registration asks for full name, email/Gmail, phone, password and delivery address.
- There is no OTP flow, as requested.
- Passwords are stored as secure password hashes, not plain text.
- Change SECRET_KEY to a long random secret before deployment.
- Do not deploy Flask's debug server. Use a production WSGI server and HTTPS.
- The current product images are illustrative remote Unsplash images, not guaranteed exact Jumia product photos.
- The shown prices are the previously agreed website prices, not live Jumia prices.
- The displayed size ranges are starter options based on sizes seen on some Jumia listings; they are not verified stock for every exact shoe. Confirm the seller's actual size availability before taking payment.
- Delivery charges are separate and should be confirmed with the customer.
- WhatsApp orders open a message to +233591550396.
- For a real public store, add CSRF protection, rate limiting, secure cookie settings, database backups and an order/inventory management system before launch.
