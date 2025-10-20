from flask import Flask, render_template, request

app = Flask(__name__)

# Menu dictionary
menu = {
    "coffee": 20,
    "tea": 20,
    "sandwich": 60,
    "cake": 25,
    "pizza": 90,
    "burger": 40,
    "pasta": 35,
    "mojito": 50,
    "milkshake": 30,
    "green tea": 25,
    "french fries": 40,
    "salad": 30,
    "soup": 25,
    "momos": 40,
    "ice cream": 20,
    "donut": 15,
    "pastry": 20,
    "smoothie": 45,
    "hot chocolate": 30,
    "cold coffee": 40,
    "samosa": 15
    
}

@app.route("/", methods=["GET", "POST"])
def order():
    order_total = 0
    order_list = []

    if request.method == "POST":
        for item_name in menu:
            qty = request.form.get(item_name)
            if qty and int(qty) > 0:
                quantity = int(qty)
                cost = menu[item_name] * quantity
                order_total += cost
                order_list.append((item_name, quantity, cost))
        return render_template("summary.html", order_list=order_list, order_total=order_total)

    return render_template("index.html", menu=menu)

if __name__ == "__main__":
    app.run(debug=True)
