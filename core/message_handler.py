from state.manager import (
    get_user_state,
    set_user_state,
    add_to_cart,
    get_selected_item,
    set_selelected_item,
    initialize_user,
    reset_user,
    get_cart_summary,
)
from core.menu import menu_handler
from state.states import States


class MessageHandler:

    def handle_message(self, user, message):
        try:
            message = int(message.strip())
            initialize_user(user)
            state = get_user_state(user)

            if state == States.START:
                set_user_state(user, States.MENU)
                return f"Welcome. Choose an item from the menu. \n\n {menu_handler.get_available_items()} "

            elif state == States.MENU:
                item = menu_handler.get_item(message)
                if item is None:
                    return (
                        "Invalid menu item. Please select a valid item from the menu."
                    )
                set_user_state(user, States.AWAITING_QUANTITY)
                set_selelected_item(user, message)
                return f"You selected {item['name']}. How many would you like?"

            elif state == States.AWAITING_QUANTITY:
                item_details = menu_handler.get_item(get_selected_item(user))
                if item_details is None:
                    return "Selected item not found. Please select a valid item from the menu."
                if message <= 0:
                    return "Quantity must be at least 1. Please enter a valid quantity."
                if message > item_details["stock"]:
                    return f"Sorry, we only have {item_details['stock']} {item_details['name']}s available. Please enter a valid quantity."
                set_user_state(user, States.FINALIZING_ORDER)
                item = get_selected_item(user)
                add_to_cart(user, menu_handler.get_item(item), message)
                return f"Order saved: {message} items added. Finalize order. \nWould you like to add an item? \n1. Yes \n2. No"

            elif state == States.FINALIZING_ORDER:
                if message not in [1, 2]:
                    return "Invalid input. Please enter 1 for Yes or 2 for No."
                if message == 1:
                    set_user_state(user, States.MENU)
                    return f"Welcome. Choose an item from the menu. \n\n {menu_handler.get_available_items()} "

                else:
                    set_user_state(user, States.CHOOSING_DELIVERY_METHOD)
                    return f"Summary: {get_cart_summary(user)} \n Choose your delivery method. \n1. Pickup \n2. Delivery"

            elif state == States.CHOOSING_DELIVERY_METHOD:
                if message not in [1, 2]:
                    return "Invalid input. Please enter 1 for Pickup or 2 for Delivery."
                if message == 1:
                    reset_user(user)
                    return f"You will be notified when your order is ready for pickup!!! \nThanks for your patronage!!!"

                else:
                    reset_user(user)
                    return f"You will be notified when your order is being delivered!!! \nThanks for your patronage!!!"

            else:
                set_user_state(user, States.START)
                return "Resetting session. Start again."

        except ValueError:
            return "Invalid input. Please enter a number corresponding to the menu item or quantity."

        except Exception as e:
            return f"An error occurred: {str(e)}"


handler = MessageHandler()
