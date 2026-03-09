import mysql.connector

class SQLTable:
    def __init__(self, db_config, table_name):
        self.table_name = table_name
        self.db_config = db_config
        self.connection = mysql.connector.connect(**db_config)
        self.columns = []
        self.cursor = self.connection.cursor()

        if self._check_table_exists():
            self._update_column_names()

    def _check_table_exists(self):
        query = f"SHOW TABLES LIKE '{self.table_name}'"
        self.cursor.execute(query)
        return self.cursor.fetchone() is not None

    def _update_column_names(self):
        query = f"SHOW COLUMNS FROM {self.table_name}"
        self.cursor.execute(query)
        self.columns = [row[0] for row in self.cursor.fetchall()]

    def create_table(self, columns, extra=''):
        column_definition = ', '.join(f"`{name}` {type}" for name, type in columns.items())
        if extra:
            extra = ', ' + extra
        query = f"""
                CREATE TABLE IF NOT EXISTS {self.table_name} (
                    `id` INT AUTO_INCREMENT PRIMARY KEY,
                    {column_definition}
                    {extra}
                )
                """
        cursor = self.connection.cursor()
        try:
            cursor.execute(query)
            self.connection.commit()
        finally:
            cursor.close()
        self._update_column_names()

    def insert(self, data):
        columns = ', '.join(f"`{k}`" for k in data.keys())
        values = ', '.join(['%s'] * len(data))
        query = f"INSERT INTO `{self.table_name}` ({columns}) VALUES ({values})"
        cursor = self.connection.cursor()
        try:
            cursor.execute(query, tuple(data.values()))
            self.connection.commit()
        finally:
            cursor.close()


db_config = {
    'host': "srv221-h-st.jino.ru",
    'database': "j30084097_137",
    'user': "j30084097_137",
    'password': "Gruppa137"}

connection = mysql.connector.connect(**db_config)
cursor = connection.cursor()
cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
tables = [
    "reviews",
    "order_items",
    "orders",
    "products",
    "categories",
    "age_groups",
    "addresses",
    "clients",
    "payment1"
]

for table in tables:
    cursor.execute(f"DROP TABLE IF EXISTS {table}")

cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
connection.commit()
cursor.close()
connection.close()


# таблица Clients
clients_table = SQLTable(db_config, 'clients')
clients_table.create_table(columns={
    'client_name': 'VARCHAR(255)'
})

# таблица Addresses
addresses_table = SQLTable(db_config, 'addresses')
addresses_table.create_table(columns={
    'client_id': 'INT',
    'city': 'VARCHAR(255)',
    'street': 'VARCHAR(255)'
},
extra='FOREIGN KEY (client_id) REFERENCES clients(id)'
)

# таблица Age_Groups
age_groups_table = SQLTable(db_config, 'age_groups')
age_groups_table.create_table(columns={
    'group_name': 'VARCHAR(255)'
})

# таблица Categories
categories_table = SQLTable(db_config, 'categories')
categories_table.create_table(columns={
    'group_id': 'INT NOT NULL',
    'category_name': 'VARCHAR(255)'
},
extra='FOREIGN KEY (group_id) REFERENCES age_groups(id)'
)

# таблица Products
products_table = SQLTable(db_config, 'products')
products_table.create_table(columns={
    'category_id': 'INT NOT NULL',
    'product_name': 'VARCHAR(255)'
},
extra='FOREIGN KEY (category_id) REFERENCES categories(id)'
)

# таблица Payments
payment1_table = SQLTable(db_config, 'payment1')
payment1_table.create_table(columns={
    'type_of_payment': 'VARCHAR(255)'
})

# таблица Orders
orders_table = SQLTable(db_config, 'orders')
orders_table.create_table(columns={
    'client_id': 'INT NOT NULL',
    'payment_id': 'INT NOT NULL',
    'data_delivery': 'VARCHAR(255)',
    'the_choice_of_receiving': 'VARCHAR(255)'
},
extra='FOREIGN KEY (client_id) REFERENCES clients(id), FOREIGN KEY (payment_id) REFERENCES payment1(id)'
)

# таблица Order_Items
order_items_table = SQLTable(db_config, 'order_items')
order_items_table.create_table(columns={
    'order_id': 'INT NOT NULL',
    'product_id': 'INT NOT NULL'
},
extra='FOREIGN KEY (order_id) REFERENCES orders(id), FOREIGN KEY (product_id) REFERENCES products(id)'
)

# таблица Reviews
reviews_table = SQLTable(db_config, 'reviews')
reviews_table.create_table(columns={
    'client_id': 'INT NOT NULL',
    'product_id': 'INT NOT NULL',
    'rating': 'INT',
    'comment': 'VARCHAR(255)'
},
extra='FOREIGN KEY (client_id) REFERENCES clients(id), FOREIGN KEY (product_id) REFERENCES products(id)'
)


# Заполняем таблицы

age_groups_table.insert({'group_name': 'for children'})
age_groups_table.insert({'group_name': 'for teenagers'})
age_groups_table.insert({'group_name': 'for adults'})


categories_table.insert({'group_id': 1, 'category_name': 'toys'})
categories_table.insert({'group_id': 1, 'category_name': 'furniture'})
categories_table.insert({'group_id': 1, 'category_name': 'clothes'})
categories_table.insert({'group_id': 2, 'category_name': 'electronics'})
categories_table.insert({'group_id': 2, 'category_name': 'stationary'})
categories_table.insert({'group_id': 2, 'category_name': 'accessories'})
categories_table.insert({'group_id': 3, 'category_name': 'for_garden'})
categories_table.insert({'group_id': 3, 'category_name': 'pharmacy'})
categories_table.insert({'group_id': 3, 'category_name': 'care_cosmetics'})


payment1_table.insert({'type_of_payment': 'cash'})
payment1_table.insert({'type_of_payment': 'card'})
payment1_table.insert({'type_of_payment': 'online'})


clients_table.insert({'client_name': 'Anton'})
clients_table.insert({'client_name': 'Maxim'})
clients_table.insert({'client_name': 'Valeria'})


addresses_table.insert({'client_id': 1, 'city': 'Moscow', 'street': 'Sergei Eisenstein st, 8c5'})
addresses_table.insert({'client_id': 2, 'city': 'Moscow', 'street': 'Obolensky lane, 9k1'})
addresses_table.insert({'client_id': 3, 'city': 'Moscow', 'street': 'Gamsonovsky lane, 5c3'})


products_table.insert({'category_id': 1, 'product_name': 'soft toys'})
products_table.insert({'category_id': 2, 'product_name': 'bed'})
products_table.insert({'category_id': 3, 'product_name': 'dress'})
products_table.insert({'category_id': 1, 'product_name': 'lego'})
products_table.insert({'category_id': 2, 'product_name': 'table'})
products_table.insert({'category_id': 3, 'product_name': 'shoes'})
products_table.insert({'category_id': 1, 'product_name': 'dolls'})
products_table.insert({'category_id': 2, 'product_name': 'wardrobe'})
products_table.insert({'category_id': 3, 'product_name': 'outwear'})

products_table.insert({'category_id': 4, 'product_name': 'phone'})
products_table.insert({'category_id': 5, 'product_name': 'pencil case'})
products_table.insert({'category_id': 6, 'product_name': 'earrings'})
products_table.insert({'category_id': 4, 'product_name': 'laptop'})
products_table.insert({'category_id': 5, 'product_name': 'copybook'})
products_table.insert({'category_id': 6, 'product_name': 'bandana'})
products_table.insert({'category_id': 4, 'product_name': 'smart watch'})
products_table.insert({'category_id': 5, 'product_name': 'markers'})
products_table.insert({'category_id': 6, 'product_name': 'bag'})

products_table.insert({'category_id': 7, 'product_name': 'seeds'})
products_table.insert({'category_id': 8, 'product_name': 'blood pressure pills'})
products_table.insert({'category_id': 9, 'product_name': 'anti-wrinkle cream'})
products_table.insert({'category_id': 7, 'product_name': 'garden equipment'})
products_table.insert({'category_id': 8, 'product_name': 'vitamins'})
products_table.insert({'category_id': 9, 'product_name': 'for hair'})
products_table.insert({'category_id': 7, 'product_name': 'pots and flower stands'})
products_table.insert({'category_id': 8, 'product_name': 'food additives'})
products_table.insert({'category_id': 9, 'product_name': 'suntan products'})

orders_table.insert({'client_id': 1, 'payment_id': 1, 'data_delivery': '28.03', 'the_choice_of_receiving': 'home delivery'})
orders_table.insert({'client_id': 2, 'payment_id': 2, 'data_delivery': '15.07', 'the_choice_of_receiving': 'pickup'})
orders_table.insert({'client_id': 3, 'payment_id': 1, 'data_delivery': '06.06', 'the_choice_of_receiving': 'home delivery'})


order_items_table.insert({'order_id': 1, 'product_id': 1})
order_items_table.insert({'order_id': 1, 'product_id': 2})
order_items_table.insert({'order_id': 2, 'product_id': 5})
order_items_table.insert({'order_id': 3, 'product_id': 8})
order_items_table.insert({'order_id': 3, 'product_id': 9})


reviews_table.insert({'client_id': 1, 'product_id': 1, 'rating': 5, 'comment': 'Well done'})
reviews_table.insert({'client_id': 2, 'product_id': 5, 'rating': 3, 'comment': 'I thought it would be better'})
reviews_table.insert({'client_id': 3, 'product_id': 8, 'rating': 5, 'comment': 'Best of the best'})
