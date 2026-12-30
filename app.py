import os, sqlite3
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "sneakers.db")
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-before-deployment-to-a-long-random-secret")

WHATSAPP_NUMBER = "233591550396"

# Prices are the previously agreed website prices (GH₵), not live Jumia quotes.
# Size ranges are starter options based on EU sizes seen on Jumia listings.
# Confirm each exact seller's stock before accepting orders.
PRODUCTS = [
    {"id":1,"name":"TOUPHY White Sneakers","price":106,"category":"Casual","description":"Clean white low-top sneakers for everyday casual outfits. Easy to pair with jeans, chinos and shorts.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1549298916-b41d501d3772?w=900"},
    {"id":2,"name":"Khaki Brown Sneakers","price":109,"category":"Casual","description":"Warm khaki-brown casual sneakers with a versatile everyday look.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1495555961986-6d4c1ecb7be3?w=900"},
    {"id":3,"name":"Classic Black Low-Tops","price":98,"category":"Casual","description":"Simple black low-top sneakers for daily wear and relaxed outfits.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1460353581641-37baddab0fa2?w=900"},
    {"id":4,"name":"White Classic Sneakers","price":66,"category":"Casual","description":"Minimal white casual sneakers with a clean, easy-to-style profile.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1552346154-21d32810aba3?w=900"},
    {"id":5,"name":"Black & White Board Shoes","price":149,"category":"Streetwear","description":"Black-and-white board-style sneakers for a bold streetwear look.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1600185365483-26d7a4cc7519?w=900"},
    {"id":6,"name":"Black Sports Sneakers","price":53,"category":"Sports","description":"Lightweight-looking black sports style for casual activity and everyday comfort.","sizes":[40,41,42,43,44,45],"image":"https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=900"},
    {"id":7,"name":"Black & Green Sport Sneakers","price":142,"category":"Sports","description":"Black sports sneakers with green accents for a sporty statement.","sizes":[40,41,42,43,44,45],"image":"https://images.unsplash.com/photo-1551107696-a4b0c5a0d9a2?w=900"},
    {"id":8,"name":"Black Running Sneakers","price":122,"category":"Sports","description":"Black running-inspired sneakers for casual wear and everyday outings.","sizes":[40,41,42,43,44,45,46],"image":"https://images.unsplash.com/photo-1556906781-9a412961c28c?w=900"},
    {"id":9,"name":"White Board Sneakers","price":122,"category":"Streetwear","description":"White board-style sneakers for a fresh casual look.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=900"},
    {"id":10,"name":"Black & White Chunky Sneakers","price":130,"category":"Streetwear","description":"Chunky black-and-white sneakers with a bold streetwear silhouette.","sizes":[40,41,42,43,44,45],"image":"https://images.unsplash.com/photo-1514989940723-e8e51635b782?w=900"},
    {"id":11,"name":"Grey High-Tops","price":109,"category":"High-tops","description":"Grey high-top sneakers that pair well with jeans and casual streetwear.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=900"},
    {"id":12,"name":"Black High-Tops","price":109,"category":"High-tops","description":"Black high-top sneakers for a classic streetwear outfit.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=900"},
    {"id":13,"name":"Beige High-Tops","price":109,"category":"High-tops","description":"Beige high-top sneakers with a neutral colourway.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1495555961986-6d4c1ecb7be3?w=900"},
    {"id":14,"name":"Black Martin Boots","price":142,"category":"Boots","description":"Black lace-up boot-inspired footwear for a stronger casual look.","sizes":[40,41,42,43,44,45],"image":"https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=900"},
    {"id":15,"name":"White Skate Sneakers","price":120,"category":"Streetwear","description":"White skate-inspired sneakers for casual outfits and everyday wear.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1552346154-21d32810aba3?w=900"},
    {"id":16,"name":"Brown Outdoor Sneakers","price":93,"category":"Outdoor","description":"Brown outdoor-inspired sneakers for relaxed everyday styling.","sizes":[40,41,42,43,44,45],"image":"https://images.unsplash.com/photo-1460353581641-37baddab0fa2?w=900"},
    {"id":17,"name":"White Fashion Sneakers","price":132,"category":"Casual","description":"White fashion sneakers designed to complement casual outfits.","sizes":[39,40,41,42,43,44],"image":"https://images.unsplash.com/photo-1549298916-b41d501d3772?w=900"},
    {"id":18,"name":"Blue & Red Basketball Sneakers","price":148,"category":"Basketball","description":"Blue-and-red basketball-inspired sneakers with a standout sporty look.","sizes":[40,41,42,43,44,45],"image":"https://images.unsplash.com/photo-1551107696-a4b0c5a0d9a2?w=900"},
    {"id":19,"name":"Grey Mesh Running Shoes","price":88,"category":"Sports","description":"Grey mesh running-inspired shoes for a breathable-looking sporty style.","sizes":[40,41,42,43,44,45,46],"image":"https://images.unsplash.com/photo-1556906781-9a412961c28c?w=900"},
    {"id":20,"name":"Black & Blue Sport Sneakers","price":90,"category":"Sports","description":"Black sports sneakers with blue accents for an athletic casual look.","sizes":[40,41,42,43,44,45],"image":"https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=900"},
]

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT NOT NULL,
            address TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please create an account or log in before shopping.", "warning")
            return redirect(url_for("register"))
        return view(*args, **kwargs)
    return wrapped

@app.context_processor
def shared():
    return {"cart_count": sum(item["quantity"] for item in session.get("cart", [])),
            "whatsapp_number": WHATSAPP_NUMBER}

@app.route("/")
def home():
    return render_template("home.html", products=PRODUCTS)

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        name = request.form.get("full_name","").strip()
        email = request.form.get("email","").strip().lower()
        phone = request.form.get("phone","").strip()
        address = request.form.get("address","").strip()
        password = request.form.get("password","")
        if not all([name,email,phone,address,password]):
            flash("Please complete every field.", "danger")
        elif len(password) < 8:
            flash("Use a password with at least 8 characters.", "danger")
        else:
            try:
                with db() as conn:
                    cur = conn.execute(
                        "INSERT INTO users(full_name,email,phone,address,password_hash) VALUES(?,?,?,?,?)",
                        (name,email,phone,address,generate_password_hash(password)))
                    session["user_id"] = cur.lastrowid
                    session["full_name"] = name
                session["cart"] = []
                flash("Your account has been created. Welcome!", "success")
                return redirect(url_for("home"))
            except sqlite3.IntegrityError:
                flash("That email already has an account. Please log in.", "warning")
                return redirect(url_for("login"))
    return render_template("auth.html", mode="register")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email","").strip().lower()
        password = request.form.get("password","")
        with db() as conn:
            user = conn.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["full_name"] = user["full_name"]
            flash("You are logged in.", "success")
            return redirect(url_for("home"))
        flash("Email or password is incorrect.", "danger")
    return render_template("auth.html", mode="login")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))

@app.route("/product/<int:product_id>")
@login_required
def product_detail(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return "Product not found", 404
    return render_template("product.html", product=product)

@app.route("/cart")
@login_required
def cart():
    cart_items = []
    for entry in session.get("cart", []):
        product = next((p for p in PRODUCTS if p["id"] == entry["product_id"]), None)
        if product:
            cart_items.append({**product, "quantity": entry["quantity"], "size": entry["size"]})
    total = sum(x["price"] * x["quantity"] for x in cart_items)
    return render_template("cart.html", items=cart_items, total=total)

@app.route("/cart/add", methods=["POST"])
@login_required
def add_to_cart():
    product_id = int(request.form.get("product_id", 0))
    size = int(request.form.get("size", 0))
    quantity = max(1, min(int(request.form.get("quantity", 1)), 20))
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product or size not in product["sizes"]:
        flash("Please choose a valid available size.", "danger")
        return redirect(request.referrer or url_for("home"))
    cart_items = session.get("cart", [])
    match = next((x for x in cart_items if x["product_id"] == product_id and x["size"] == size), None)
    if match:
        match["quantity"] = min(20, match["quantity"] + quantity)
    else:
        cart_items.append({"product_id": product_id, "size": size, "quantity": quantity})
    session["cart"] = cart_items
    flash("Added to your cart.", "success")
    return redirect(url_for("cart"))

@app.route("/cart/update", methods=["POST"])
@login_required
def update_cart():
    index = int(request.form.get("index", -1))
    action = request.form.get("action")
    items = session.get("cart", [])
    if 0 <= index < len(items):
        if action == "plus":
            items[index]["quantity"] = min(20, items[index]["quantity"] + 1)
        elif action == "minus":
            items[index]["quantity"] -= 1
            if items[index]["quantity"] <= 0:
                items.pop(index)
        elif action == "remove":
            items.pop(index)
    session["cart"] = items
    return redirect(url_for("cart"))

@app.route("/cart/whatsapp")
@login_required
def whatsapp_order():
    items = []
    for entry in session.get("cart", []):
        product = next((p for p in PRODUCTS if p["id"] == entry["product_id"]), None)
        if product:
            items.append((product, entry))
    if not items:
        flash("Your cart is empty.", "warning")
        return redirect(url_for("home"))
    total = sum(p["price"] * e["quantity"] for p,e in items)
    lines = ["Hello Premium Sneakers Ghana, I would like to discuss this order:",
             f"Customer: {session.get('full_name','')}", ""]
    for p,e in items:
        lines.append(f"- {p['name']} | EU {e['size']} | Qty {e['quantity']} | GH₵{p['price']*e['quantity']}")
    lines += ["", f"Subtotal: GH₵{total}", "Please confirm availability and delivery fee. I would like to discuss payment and delivery."]
    from urllib.parse import quote
    return redirect("https://wa.me/" + WHATSAPP_NUMBER + "?text=" + quote("\n".join(lines)))

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
