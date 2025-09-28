import sqlite3

class Database:
    def __init__(self, mydatabase):
        self.con = sqlite3.connect(mydatabase)
        self.cur = self.con.cursor()
        sql = """
            CREATE TABLE IF NOT EXISTS library(
            id Integer PRIMARY KEY,
            name Text, 
            description Text,
            title Text,
            author Text,
            year Text,
            ISBN Text
            )
        """
        self.cur.execute(sql)
        self.con.commit()

    def insert(self, name, description, title, author, year, isbn):
        self.cur.execute(
            "INSERT INTO library VALUES (NULL,?,?,?,?,?,?)",
            (name, description, title, author, year, isbn)
        )
        self.con.commit()

    def fetch(self):
        self.cur.execute("SELECT * FROM library")
        rows = self.cur.fetchall()
        return rows

    def remove(self, id):
        self.cur.execute("DELETE FROM library WHERE id = ?", (id,))
        self.con.commit()

    def update(self, id, name, description, title, author, year, isbn):
        self.cur.execute(
            "UPDATE library SET name = ?, description = ?, title = ?, author = ?, year = ?, isbn = ? WHERE id = ?",
            (name, description, title, author, year, isbn, id)
        )
        self.con.commit()
