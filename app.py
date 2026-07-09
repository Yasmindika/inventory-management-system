from flask import Flask, jsonify, request
from data import inventory
from api import get_product_by_barcode

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to the Inventory Management System!"


@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory)


@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_inventory_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            return jsonify(item)

    return jsonify({"message": "Item not found"}), 404


@app.route("/inventory", methods=["POST"])
def add_inventory_item():
    new_item = request.get_json()

    if not new_item:
        return jsonify({"message": "No data provided"}), 400

    if inventory:
        new_item["id"] = max(item["id"] for item in inventory) + 1
    else:
        new_item["id"] = 1

    inventory.append(new_item)

    return jsonify(new_item), 201


@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_inventory_item(item_id):
    updated_data = request.get_json()

    for item in inventory:
        if item["id"] == item_id:
            item.update(updated_data)
            return jsonify(item)

    return jsonify({"message": "Item not found"}), 404


@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_inventory_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            inventory.remove(item)
            return jsonify({"message": "Item deleted successfully"}), 200

    return jsonify({"message": "Item not found"}), 404


@app.route("/product/<barcode>", methods=["GET"])
def get_product(barcode):
    product = get_product_by_barcode(barcode)

    if product:
        return jsonify(product)

    return jsonify({"message": "Product not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)