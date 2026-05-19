products_table = """CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT NOT NULL,
            bought  INTEGER DEFAULT 0
)             
"""

insert_product = 'INSERT INTO products (product) VALUES (?)'


select_product = 'SELECT * FROM products'

select_products_bought = 'SELECT id, product, bought FROM products WHERE bought = 1'

select_products_unbought = 'SELECT id, product, bought FROM products WHERE bought = 0'


update_product = 'UPDATE products SET product = ? WHERE id = ?'

delete_product = 'DELETE FROM products WHERE id = ?'