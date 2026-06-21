import mysql.connector
from sql_connection import get_sql_connection

def get_all_products(connection):
    cursor = connection.cursor()

    query = """
        SELECT products.product_id,
               products.name,
               products.uom_id,
               products.price_per_unit,
               uom.uom_name
        FROM products
        INNER JOIN uom ON uom.uom_id = products.uom_id
    """
    cursor.execute(query)

    response = []
    for (product_id, name, uom_id, price_per_unit, uom_name) in cursor:
        response.append({
            'product_id': product_id,
            'name': name,
            'uom_id': uom_id,
            'price_per_unit': price_per_unit,
            'uom_name': uom_name
        })

    cursor.close()
    return response


def insert_new_product(connection, product):
    cursor = connection.cursor()

    query = """
        INSERT INTO products (name, uom_id, price_per_unit)
        VALUES (%s, %s, %s)
    """
    data = (product['product_name'], int(product['uom_id']), float(product['price_per_unit']))

    cursor.execute(query, data)
    connection.commit()

    product_id = cursor.lastrowid
    cursor.close()
    return product_id


def delete_product(connection, product_id):
    cursor = connection.cursor()
    query = ("DELETE FROM products where product_id=" + str(product_id))
    cursor.execute(query)
    connection.commit()

    return cursor.lastrowid


if __name__ == '__main__':
    connection = get_sql_connection()

    products = get_all_products(connection)
    print("Products before insert:", products)

    new_id = insert_new_product(connection, {
        'product_name': 'peanut butter',
        'uom_id': 1,
        'price_per_unit': 400
    })
    print("Inserted product ID:", new_id)

    products = get_all_products(connection)
    print("Products after insert:", products)

    connection.close()
