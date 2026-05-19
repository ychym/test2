import sqlite3

from config import path_db
from db import queries

def init_db():
    conn = sqlite3.connect(path_db) 
    cursor = conn.cursor()    
    cursor.execute(queries.products_table)
    #cursor.execute("SELECT * FROM tasks")#str katary kabyl algany uchun myntip jazuu sunushtalbait
    conn.commit() 
    conn.close()

def add_product(product):
    conn = sqlite3.connect(path_db) 
    cursor = conn.cursor()   
    cursor.execute(queries.insert_product, (product, ))
    conn.commit() 
    product_id = cursor.lastrowid
    conn.close()
    return product_id

def update_product(product_id, new_product):
    conn = sqlite3.connect(path_db) 
    cursor = conn.cursor()   
    cursor.execute(queries.update_product, (new_product, product_id))
    conn.commit() 
    conn.close()

def delete_product(product_id):
    conn = sqlite3.connect(path_db) 
    cursor = conn.cursor()   
    cursor.execute(queries.delete_product, (product_id, ))
    conn.commit() 
    conn.close()

def get_products(filter_type):
    conn = sqlite3.connect(path_db) 
    cursor = conn.cursor() 
    if filter_type == 'all':  
        cursor.execute(queries.select_product)
    elif filter_type == 'bought':
        cursor.execute(queries.select_products_bought)
    elif filter_type == 'unbought':
        cursor.execute(queries.select_products_unbought)

    products = cursor.fetchall()
    conn.close()
    return products
