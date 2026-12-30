from database.connection import execute, fetch_all

PUBLIC = "found_item_id, finder_id, item_name, category, found_date, location, status"

def create(item):
    return execute("INSERT INTO found_items (finder_id,item_name,category,description,found_date,location,image_path) "
                   "VALUES (%s,%s,%s,%s,%s,%s,%s)",
                   (item.finder_id, item.item_name, item.category, item.description,
                    item.found_date, item.location, item.image_path))

def by_owner(owner_id):
    return fetch_all("SELECT * FROM found_items WHERE finder_id=%s ORDER BY found_date DESC", (owner_id,))

def search(name=None, category=None, location=None, day=None, status=None):
    sql, params = f"SELECT {PUBLIC} FROM found_items WHERE 1=1", []
    for clause, value in (("item_name LIKE %s", name and f"%{name}%"), ("category=%s", category),
                          ("location LIKE %s", location and f"%{location}%"),
                          ("found_date=%s", day), ("status=%s", status)):
        if value:
            sql += " AND " + clause
            params.append(value)
    return fetch_all(sql + " ORDER BY found_date DESC", tuple(params))

def update(item_id, owner_id, name, category, description, location):
    execute("UPDATE found_items SET item_name=%s, category=%s, description=%s, location=%s "
            "WHERE found_item_id=%s AND finder_id=%s AND status='AVAILABLE'",
            (name, category, description, location, item_id, owner_id))

def set_status(item_id, status):
    execute("UPDATE found_items SET status=%s WHERE found_item_id=%s", (status, item_id))
