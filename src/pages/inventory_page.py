import logging


class Inventory:
    def __init__(self,page):
        self.page = page

    def select_products(self,list_of_products):
        logging.debug(f"To select products: {list_of_products}")
        list_of_locators = self.page.locator("xpath=//div[@class='inventory_item']").all()
        for item in list_of_locators:
            item_name = item.locator('xpath=//img').get_attribute("alt")
            print(item_name)
            if item_name in list_of_products:
                item.locator("xpath=//button[text()='Add to cart']").click()

    def click_cart_link(self):
        logging.debug("click cart link button")
        self.page.locator("css=.shopping_cart_link").click()

    def get_selected_cart_items(self):
        logging.debug("Getting names of selected cart items")
        return self.page.locator("xpath=//div[@class='cart_list']//div[@class='cart_item_label']/a/div").all_inner_texts()