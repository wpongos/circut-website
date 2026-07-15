from flask import Flask, render_template, request, jsonify, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "circut-secret-key-change-in-production"


# Hero Landing Page (Canva Retro Vibe)
@app.route("/")
def landing():
    return render_template("index.html")


# Current Store Page (The 5 Circut Mini options)
@app.route("/store")
def store():
    return render_template("store.html")


# Dynamic Route for product configurator
@app.route("/box<int:box_id>")
def box_detail(box_id):
    return render_template("box1.html", box_number=box_id)

# ADD THIS NEW ROUTE BELOW IT:


@app.route("/buy/box1")
def buy_box1():
    return render_template("buy_box1.html")


# Dedicated Bag / Cart Page
@app.route("/cart")
def cart():
    bag_items = session.get("bag", [])
    raw_subtotal = sum(float(item.get("totalPrice", 0)) for item in bag_items)
    formatted_subtotal = f"{raw_subtotal:.2f}"
    return render_template("cart.html", bag_items=bag_items, subtotal=formatted_subtotal)


# API Endpoints
@app.route("/api/add-to-bag", methods=["POST"])
def add_to_bag():
    data = request.get_json()
    bag = session.get("bag", [])

    if "totalPrice" in data:
        data["totalPrice"] = f"{float(data['totalPrice']):.2f}"

    data["id"] = len(bag) + 1
    bag.append(data)

    session["bag"] = bag
    session.modified = True

    return jsonify({"status": "success", "redirect_url": "/cart"})


@app.route("/api/remove-from-bag", methods=["POST"])
def remove_from_bag():
    item_id = request.json.get("id")
    bag = session.get("bag", [])
    session["bag"] = [item for item in bag if int(
        item.get("id", 0)) != int(item_id)]
    session.modified = True
    return jsonify({"status": "success"})


if __name__ == "__main__":
    app.run(debug=True, port=8000)
