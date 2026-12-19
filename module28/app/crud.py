from typing import List,Optional
import sqlite3
from models import Item
from database import get_db_conn, init_db

def create_item(item: Item):
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO items (name, description) VALUES (?, ?)", (item.name, item.description,))
    conn.commit()
    conn.close()
    return cursor.lastrowid

def get_items()->List[Item]:
    conn = get_db_conn()
    items = conn.execute('select * from items').fetchall()
    conn.close()
    return [Item(**dict(item)) for item in items]

def get_item(id:int)->Optional[Item]:
    conn = get_db_conn()
    item = conn.execute('select * from items WHERE id=?',(id,)).fetchone()
    conn.close()
    if item is None:
        return None
    return item

def update_item(id:int, item:Item)->bool:
    conn = get_db_conn()
    cursor=conn.cursor()
    cursor.execute("""UPDATE items SET name=?,description=? WHERE id=? """,
    (item.name,item.description,id))
    conn.commit()

    return cursor.rowcount==1

def delete_item(id: int) -> bool:
    conn = get_db_conn()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM items WHERE id=?", (id,))
    conn.commit()

    deleted = cursor.rowcount == 1
    conn.close()

    return deleted

    # i1=Item(id=1, name="XYZ", description="Updated")
    # print(dict(get_item(3)))
if __name__ == "__main__":
        print(delete_item(1))

