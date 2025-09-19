import mysql.connector



def get_order_status(order_id:int):
    cnx = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='pandeyji_eatery',

    )

    cursor = cnx.cursor()

    query = ("SELECT status FROM order_tracking WHERE order_id = %s")

    cursor.execute(query,(order_id,)) #he comma makes it a tuple (required by MySQL connector for parameters).

    result = cursor.fetchone()

    cursor.close()
    cnx.close()
    if result is not None:
        return result[0]
    else:
        return None
    
def get_next_order_id():
    cnx = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='pandeyji_eatery',

    )

    cursor = cnx.cursor()

    query = 'select max(order_id) from pandeyji_eatery.orders'
    cursor.execute(query)

    result = cursor.fetchone()[0]

    cursor.close()
    cnx.close()

    if result is None:
        return 1
    return result+1

def insert_order_item(food_item,quantity,order_id):
    cnx = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='pandeyji_eatery',

    )
    try:
        cursor = cnx.cursor()
        #Calling stored procedure
        cursor.callproc('insert_order_item',(food_item,quantity,order_id))
        cnx.commit()

        cursor.close()
        cnx.close()

        print('Order item inserted successfully!')
        return 1
    
    except mysql.connector.Error as err:
        print(f'Error inserting order item: {err}')
        cnx.rollback()
        return -1
    
    except Exception as e:
        print(f'An Error Occurred: {e}')
        cnx.rollback()
        return -1
    

def get_total_order_price(order_id):
    cnx = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='pandeyji_eatery',

    )

    cursor = cnx.cursor()
    query = f"SELECT get_total_order_price({order_id})"
    cursor.execute(query)

    result = cursor.fetchone()[0]

    cursor.close()
    cnx.close()

    return result

def insert_order_tracking(order_id, status):
    cnx = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='pandeyji_eatery',

    )
 
    cursor = cnx.cursor()

    # Inserting the record into the order_tracking table
    insert_query = "INSERT INTO order_tracking (order_id, status) VALUES (%s, %s)"
    cursor.execute(insert_query, (order_id, status))

    # Committing the changes
    cnx.commit()

    # Closing the cursor
    cursor.close()
    cnx.close()
