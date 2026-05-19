import flet as ft
from db import main_db

def main(page: ft.Page):
    header = ft.Text("Shopping list!", size = 20)
    product_list = ft.Column()

    filter_type = 'all'

    def load_products():
        product_list.controls.clear()# clear before adding new data
        for product_id, product_text, sold in main_db.get_products(filter_type=filter_type):
            product_list.controls.append(veiw_products(product_id=product_id, product_text=product_text))


    def veiw_products(product_id, product_text, sold = None):


        def enable_edit(e):
            if product_field.read_only == True:
                product_field.read_only = False
            else:
                product_field.read_only = True

        def save_product(e):
            main_db.update_product(product_id = product_id, new_product = product_field.value)
            product_field.read_only = True

        def delete_product(e):
            main_db.delete_product(product_id = product_id)
            product_list.controls.remove(row)
           
        product_field = ft.TextField(read_only = True, value = (product_text), expand = True)
        edit_button = ft.IconButton(icon = ft.Icons.EDIT, on_click = enable_edit)
        save_button = ft.IconButton(icon = ft.Icons.SAVE, on_click = save_product)
        delete_button = ft.IconButton(icon = ft.Icons.DELETE, on_click = delete_product)

        row = ft.Row([product_field, edit_button, save_button, delete_button])

        return row

    def add_product_db(e):
        if product_input.value:
            product = product_input.value
            product_id = main_db.add_product(product = product)
            #print(f'The product {product} added - ID is {product_id}')
            product_list.controls.append(veiw_products(product_id = product_id, product_text = product))
            product_input.value = None
        
    product_input = ft.TextField(label = "Enter product", expand = True, on_submit = add_product_db)
    product_button = ft.IconButton(icon = ft.Icons.ADD, on_click = add_product_db)

    send_product = ft.Row([product_input, product_button])
    
    def set_filter(filter_value):
      nonlocal filter_type
      filter_type = filter_value
      load_products()
    
    filter_buttons = ft.Row([
        ft.ElevatedButton('All products', on_click=lambda e: set_filter('all'), icon=ft.Icons.ALL_INBOX),
        ft.ElevatedButton('Bought products', on_click=lambda e: set_filter('bought'),  icon=ft.Icons.WATCH),
        ft.ElevatedButton('Unbought products', on_click=lambda e: set_filter('unbought'),  icon=ft.Icons.CHECK_BOX)
    ], alignment=ft.MainAxisAlignment.SPACE_AROUND)

    page.add(header, send_product, filter_buttons, product_list)
    load_products()

if __name__ == "__main__":
    main_db.init_db()
    ft.run(main)
