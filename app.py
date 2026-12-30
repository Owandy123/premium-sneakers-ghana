from flask import Flask, render_template, request
from urllib.parse import quote

app = Flask(__name__)

COMPANY = {
    "name": "K n Tiling Services",
    "phone_display": "0554 04 6375",
    "phone_digits": "233554046375",
    "email": "donandydetiler@gmail.com",
    "tagline": "Quality Work, Lasting Results.",
    "location": "Ghana",
}

SERVICES = [
    {
        "name": "Tiling",
        "description": "Floor tiling, wall tiling, bathroom tiling and kitchen tiling, with careful attention to neat finishes.",
        "icon": "▦",
    },
    {
        "name": "General Construction",
        "description": "General building and construction work for residential and commercial projects.",
        "icon": "⌂",
    },
    {
        "name": "Chinese Door Installation",
        "description": "Professional installation of modern Chinese doors, with attention to fit and finish.",
        "icon": "▣",
    },
    {
        "name": "Waterproofing",
        "description": "Waterproofing work to help protect buildings and wet areas from water penetration.",
        "icon": "◈",
    },
]

@app.context_processor
def inject_company():
    return {"company": COMPANY, "services": SERVICES}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        service = request.form.get("service", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not phone or not message:
            return render_template("contact.html", error="Please complete your name, phone number and message.")

        enquiry = (
            f"Hello {COMPANY['name']}, I would like to request a quote.\\n"
            f"Name: {name}\\nPhone: {phone}\\nService: {service or 'Not specified'}\\n"
            f"Project details: {message}"
        )
        whatsapp_url = "https://wa.me/" + COMPANY["phone_digits"] + "?text=" + quote(enquiry)
        return render_template("contact.html", whatsapp_url=whatsapp_url, submitted=True)

    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
