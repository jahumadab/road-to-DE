import psycopg2
import pandas as pd





# crear tablas
conn = psycopg2.connect(
    dbname="rottentomatoesdb",
    user="postgres",
    host="localhost",
    password="root",
)

cur = conn.cursor()

# eliminar FK si existe (evita fallas al cargar reviews sin movie)
cur.execute("ALTER TABLE IF EXISTS rotten_tomatoes_critic_reviews DROP CONSTRAINT IF EXISTS fk_movie;")

cur.execute( """
    CREATE TABLE IF NOT EXISTS rotten_tomatoes_movies(
                       rotten_tomatoes_id VARCHAR,
                       movie_title VARCHAR,
                       content_rating VARCHAR,
                       directors VARCHAR,
                       actors VARCHAR
                       );                       
                       """)
cur.execute( """
    CREATE TABLE IF NOT EXISTS rotten_tomatoes_critic_reviews(
                        rotten_tomatoes_id VARCHAR,
                        critic_name VARCHAR,
                        top_critic VARCHAR,
                        publisher_name VARCHAR,
                        review_type VARCHAR,
                        review_date DATE
                        );
                               """)


rotten_tomatoes_movies_table_create = """
    INSERT INTO rotten_tomatoes_movies (
                                    rotten_tomatoes_id, 
                                    movie_title, 
                                    content_rating, 
                                    directors, 
                                    actors 
                                    ) VALUES (%s, %s, %s, %s, %s)
                                    """

rotten_tomatoes_critic_reviews_table_create = """INSERT INTO rotten_tomatoes_critic_reviews (
                                    rotten_tomatoes_id, 
                                    critic_name, 
                                    top_critic, 
                                    publisher_name, 
                                    review_type, 
                                    review_date 
                                    )
                                    VALUES (%s, %s, %s, %s, %s, %s)"""

for i, row in pd.read_csv('rotten_tomatoes_movies_cleaned.csv').iterrows():
    cur.execute(rotten_tomatoes_movies_table_create, list(row))

for i, row in pd.read_csv('rotten_tomatoes_critic_reviews_cleaned.csv').iterrows():
    cur.execute(rotten_tomatoes_critic_reviews_table_create, list(row))


conn.commit()
conn.close()
