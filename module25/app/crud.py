from typing import List,Optional
import sqlite3
from models import Item
from app.database import get_db_conn

def create_item(item: Item):
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO items (name, description) VALUES (?, ?)", (item.name, item.description,))
    conn.commit()
    conn.close()
    return cursor.lastrowid

if __name__ == "__main__":
    i1=Item(id=1, name="Item 1", description="This is item 1")
    print(create_item(i1))