from database.connection import execute, fetch_all

PUBLIC = "lost_item_id, user_id, item_name, category, lost_date, location, status, description, image_path"

def create(item):
    return execute("INSERT INTO lost_items (user_id,item_name,category,description,lost_date,location,image_path) "
                   "VALUES (%s,%s,%s,%s,%s,%s,%s)",
                   (item.user_id, item.item_name, item.category, item.description,
                    item.lost_date, item.location, item.image_path))

def by_owner(owner_id):
    return fetch_all("SELECT * FROM lost_items WHERE user_id=%s ORDER BY lost_date DESC", (owner_id,))

def search(name=None, category=None, location=None, day=None, status=None):
    sql, params = f"SELECT {PUBLIC} FROM lost_items WHERE 1=1", []
    for clause, value in (("item_name LIKE %s", name and f"%{name}%"), ("category=%s", category),
                          ("location LIKE %s", location and f"%{location}%"),
                          ("lost_date=%s", day), ("status=%s", status)):
        if value:
            sql += " AND " + clause
            params.append(value)
    return fetch_all(sql + " ORDER BY lost_date DESC", tuple(params))

def update(item_id, owner_id, name, category, description, location):
    execute("UPDATE lost_items SET item_name=%s, category=%s, description=%s, location=%s "
            "WHERE lost_item_id=%s AND user_id=%s AND status='LOST'",
            (name, category, description, location, item_id, owner_id))

def set_status(item_id, status):
    execute("UPDATE lost_items SET status=%s WHERE lost_item_id=%s", (status, item_id))
