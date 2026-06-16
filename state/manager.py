users = {}


def initialize_user(user):
    if user not in users:
        users[user] = {"state": "start", "cart": [], "selected_item": None}


def reset_user(user):
    if user in users:
        del users[user]


def get_user_state(user):
    return users[user].get("state", "start")


def set_user_state(user, state):
    users[user]["state"] = state


def add_to_cart(user, item, qty):
    users[user]["cart"].append({"item": item, "qty": qty})


def get_cart(user):
    return users[user].get("cart", [])


def get_cart_summary(user):
    cart = get_cart(user)
    if not cart:
        return "Your cart is empty."
    summary = "Your cart contains:\n"
    total = 0
    for entry in cart:
        item = entry["item"]
        qty = entry["qty"]
        item_total = item["price"] * qty
        summary += f"{qty} x {item['name']} - ₦{item_total}\n"
        total += item_total
    summary += f"Total: ₦{total}"
    return summary


def get_selected_item(user):
    return users[user].get("selected_item", "")


def set_selelected_item(user, item: int):
    users[user]["selected_item"] = item
