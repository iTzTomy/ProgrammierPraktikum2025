import argparse
import json
import pprint
import sqlite3

# A1
parser = argparse.ArgumentParser(description="Verwaltung einer Buechersammlung mit SQLite.")
parser.add_argument("mode", choices=["create", "query", "import"],
                    help="Auszufuehrender Teil: create, query oder import")
args = parser.parse_args()


# A2
con = sqlite3.connect("m_sqlite3.db")


# A3
cur = con.cursor()


# A4
if args.mode == "create":

    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            title TEXT PRIMARY KEY,
            genre TEXT,
            already_read INTEGER
        )
    """)

    cur.execute("""
        INSERT OR IGNORE INTO books VALUES
            ('The Lord of The Rings', 'Fantasy', 1),
            ('1984', 'Fiction', 1),
            ('The Art of Computer Programming', 'Monograph', 0)
    """)

    # A5
    con.commit()


# A6
elif args.mode == "query":
    
    cur.execute("SELECT COUNT(title) FROM books")
    count = cur.fetchone()[0]
    print("number of entries in 'books':", count)

    # A7
    cur.execute("SELECT title FROM books WHERE genre = 'Fantasy'")
    fantasy_books = [row[0] for row in cur.fetchall()]
    print("fantasy books:")
    pprint.pprint(fantasy_books)

    # A8
    cur.execute("""
        SELECT genre, COUNT(genre) FROM books
        GROUP BY genre
        ORDER BY COUNT(genre) DESC
    """)
    rows = cur.fetchall()
    max_count = rows[0][1] if rows else 0
    most_common = [genre for genre, anzahl in rows if anzahl == max_count]
    print("most common genre(s):", most_common)


# A9
elif args.mode == "import":
    with open("m_sqlite3.json", "r", encoding="utf-8") as f:
        books = json.load(f)

    # A10
    cur.executemany("INSERT OR IGNORE INTO books VALUES (:title, :genre, 0)", books)  # mit placeholder (:title, :genre)

    con.commit()


# A11
con.close()