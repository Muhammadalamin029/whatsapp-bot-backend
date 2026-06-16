menu = {
    1: {"name": "Burger", "price": 6000, "stock": 50, "duration": 10},
    2: {"name": "Pizza", "price": 10000, "stock": 30, "duration": 15},
    3: {"name": "Salad", "price": 4000, "stock": 20, "duration": 5},
    4: {"name": "Shawarma", "price": 3500, "stock": 40, "duration": 12},
    5: {"name": "Fries", "price": 2000, "stock": 100, "duration": 7},
}


class Menu:
    def get_menu(self):
        return menu

    def get_available_items(self):
        return "\n".join(
            [
                f"{item_id}. {details['name']} - ₦{details['price']}"
                for item_id, details in menu.items()
                if details["stock"] > 0
            ]
        )

    def get_item(self, item_id: int):
        return menu[item_id] if item_id in menu else None


menu_handler = Menu()
