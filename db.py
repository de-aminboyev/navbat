# import aiosqlite
# from datetime import datetime, date

# DB = "barber.db"

# async def init_db():
#     async with aiosqlite.connect(DB) as db:

#         await db.execute("""
#         CREATE TABLE IF NOT EXISTS bookings(
#             id INTEGER PRIMARY KEY,
#             user_id INTEGER,
#             name TEXT,
#             username TEXT,
#             service TEXT,
#             time TEXT,
#             price INTEGER,
#             created_at TEXT
#         )
#         """)

#         await db.execute("CREATE TABLE IF NOT EXISTS slots(time TEXT UNIQUE)")
#         await db.execute("CREATE TABLE IF NOT EXISTS settings(id INTEGER PRIMARY KEY, address TEXT)")
#         await db.execute("INSERT OR IGNORE INTO settings VALUES(1,'Manzil yo‘q')")
#         await db.commit()


# async def get_slots():
#     async with aiosqlite.connect(DB) as db:
#         cur = await db.execute("SELECT time FROM slots")
#         return [i[0] for i in await cur.fetchall()]


# async def add_slot(t):
#     async with aiosqlite.connect(DB) as db:
#         await db.execute("INSERT OR IGNORE INTO slots VALUES(?)", (t,))
#         await db.commit()


# async def delete_slot(t):
#     async with aiosqlite.connect(DB) as db:
#         await db.execute("DELETE FROM slots WHERE time=?", (t,))
#         await db.commit()


# async def is_busy(t):
#     async with aiosqlite.connect(DB) as db:
#         cur = await db.execute("SELECT COUNT(*) FROM bookings WHERE time=?", (t,))
#         return (await cur.fetchone())[0] > 0


# async def add_booking(data):
#     async with aiosqlite.connect(DB) as db:
#         await db.execute("""
#         INSERT INTO bookings(user_id,name,username,service,time,price,created_at)
#         VALUES(?,?,?,?,?,?,?)
#         """, data)
#         await db.commit()


# async def get_user_booking(user_id):
#     async with aiosqlite.connect(DB) as db:
#         cur = await db.execute(
#             "SELECT id, service, time FROM bookings WHERE user_id=? ORDER BY id DESC LIMIT 1",
#             (user_id,)
#         )
#         return await cur.fetchone()


# async def delete_booking(booking_id):
#     async with aiosqlite.connect(DB) as db:
#         await db.execute("DELETE FROM bookings WHERE id=?", (booking_id,))
#         await db.commit()


# async def daily_income():
#     today = date.today().isoformat()
#     async with aiosqlite.connect(DB) as db:
#         cur = await db.execute("SELECT SUM(price) FROM bookings WHERE date(created_at)=?", (today,))
#         return (await cur.fetchone())[0] or 0


# async def weekly_income():
#     async with aiosqlite.connect(DB) as db:
#         cur = await db.execute("SELECT SUM(price) FROM bookings")
#         return (await cur.fetchone())[0] or 0


# async def get_address():
#     async with aiosqlite.connect(DB) as db:
#         cur = await db.execute("SELECT address FROM settings WHERE id=1")
#         return (await cur.fetchone())[0]


# async def set_address(a):
#     async with aiosqlite.connect(DB) as db:
#         await db.execute("UPDATE settings SET address=? WHERE id=1", (a,))
#         await db.commit()



































# import sqlite3


# def connect():
#     return sqlite3.connect("barber.db")


# def init_db():
#     conn = connect()
#     cur = conn.cursor()

#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS stats (
#             id INTEGER PRIMARY KEY,
#             queue INTEGER DEFAULT 0,
#             clients INTEGER DEFAULT 0
#         )
#     """)

#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS bookings (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             user_id INTEGER,
#             name TEXT,
#             phone TEXT,
#             service TEXT,
#             time TEXT,
#             payment TEXT,
#             queue INTEGER
#         )
#     """)

#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS booked_times (
#             time TEXT PRIMARY KEY
#         )
#     """)

#     cur.execute("INSERT OR IGNORE INTO stats VALUES (1,0,0)")
#     conn.commit()
#     conn.close()


# def get_booked_times():
#     conn = connect()
#     cur = conn.cursor()
#     rows = cur.execute("SELECT time FROM booked_times").fetchall()
#     conn.close()
#     return [r[0] for r in rows]


# def save_booking(data, queue):
#     conn = connect()
#     cur = conn.cursor()

#     cur.execute("UPDATE stats SET queue = queue + 1, clients = clients + 1 WHERE id=1")

#     cur.execute("""
#         INSERT INTO bookings (user_id,name,phone,service,time,payment,queue)
#         VALUES (?,?,?,?,?,?,?)
#     """, (
#         data["user_id"],
#         data["name"],
#         data["phone"],
#         data["service"],
#         data["time"],
#         data["payment"],
#         queue
#     ))

#     cur.execute("INSERT OR IGNORE INTO booked_times VALUES (?)", (data["time"],))

#     conn.commit()
#     conn.close()


# def get_queue():
#     conn = connect()
#     q = conn.execute("SELECT queue FROM stats WHERE id=1").fetchone()[0]
#     conn.close()
#     return q


# def get_stats():
#     conn = connect()
#     data = conn.execute("SELECT queue,clients FROM stats WHERE id=1").fetchone()
#     conn.close()
#     return data



















import sqlite3


def connect():
    return sqlite3.connect("barber.db")


def init_db():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS stats (
            id INTEGER PRIMARY KEY,
            queue INTEGER DEFAULT 0,
            clients INTEGER DEFAULT 0
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT,
            phone TEXT,
            service TEXT,
            time TEXT,
            payment TEXT,
            queue INTEGER
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS booked_times (
            time TEXT PRIMARY KEY
        )
    """)

    cur.execute("INSERT OR IGNORE INTO stats (id,queue,clients) VALUES (1,0,0)")

    conn.commit()
    conn.close()


def get_queue():
    conn = connect()
    q = conn.execute("SELECT queue FROM stats WHERE id=1").fetchone()[0]
    conn.close()
    return q


def save_booking(data, queue):
    conn = connect()
    cur = conn.cursor()

    cur.execute("UPDATE stats SET queue = queue + 1, clients = clients + 1 WHERE id=1")

    cur.execute("""
        INSERT INTO bookings (user_id,name,phone,service,time,payment,queue)
        VALUES (?,?,?,?,?,?,?)
    """, (
        data["user_id"],
        data["name"],
        data["phone"],
        data["service"],
        data["time"],
        data["payment"],
        queue
    ))

    cur.execute("INSERT OR IGNORE INTO booked_times VALUES (?)", (data["time"],))

    conn.commit()
    conn.close()


def get_booked_times():
    conn = connect()
    rows = conn.execute("SELECT time FROM booked_times").fetchall()
    conn.close()
    return [r[0] for r in rows]


def get_stats():
    conn = connect()
    data = conn.execute("SELECT queue,clients FROM stats WHERE id=1").fetchone()
    conn.close()
    return data