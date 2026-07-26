import sqlite3

def create_database():

    conn = sqlite3.connect("resume.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resumes(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        filename TEXT,

        ats_score INTEGER,

        match_percentage REAL,

        skills TEXT
    )
    """)

    conn.commit()

    conn.close()
def save_resume(filename, ats_score, match_percentage, skills):

    conn = sqlite3.connect("resume.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO resumes
        (filename, ats_score, match_percentage, skills)

        VALUES (?, ?, ?, ?)
        """,
        (
            filename,
            ats_score,
            match_percentage,
            ", ".join(skills)
        )
    )

    conn.commit()

    conn.close()

def get_all_resumes():

    import sqlite3

    conn = sqlite3.connect("resume.db")

    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, filename, ats_score, match_percentage, skills
    FROM resumes
    ORDER BY ats_score DESC, match_percentage DESC
    """)

    resumes = cursor.fetchall()

    conn.close()

    return resumes