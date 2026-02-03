import pandas as pd

df = pd.read_csv('rotten_tomatoes_critic_reviews.csv')

print(df.head())
print(str(df.columns.tolist()))

df['rotten_tomatoes_link'] = df['rotten_tomatoes_link'].str.replace('m/','', regex=False)
df.rename(columns={'rotten_tomatoes_link':'rotten_tomatoes_id'}, inplace=True)

df = df[['rotten_tomatoes_id','critic_name','top_critic','publisher_name','review_type','review_score','review_date']]

print(df.head(50))

print("****** VALORES NULOS ******")
print("Review Score Nulos: ", df['review_score'].isnull().sum())
print("Top Critic Nulos: ", df['top_critic'].isnull().sum())
print("Review Date Nulos: ", df['review_date'].isnull().sum())
print("id Nulos: ", df['rotten_tomatoes_id'].isnull().sum())

# nulos por pelicula
conteo_nulos = df['review_score'].isnull().groupby(df['rotten_tomatoes_id']).sum()
print("****** NULOS POR PELICULA ******")
print([conteo_nulos[conteo_nulos > 0]] )

# debido a que review_score esta en una escala diferente para cada pelicula y tiene valores nulos
# se borra la columna
df.drop(columns=['review_score'], inplace=True)

df.to_csv('rotten_tomatoes_critic_reviews_cleaned.csv', index=False)



df = pd.read_csv('rotten_tomatoes_movies.csv')
print(df['content_rating'].head())
print(str(df.columns.tolist()))

df['rotten_tomatoes_link'] = df['rotten_tomatoes_link'].str.replace('m/','', regex=False)
df.rename(columns={'rotten_tomatoes_link':'rotten_tomatoes_id'}, inplace=True)

df = df[['rotten_tomatoes_id','movie_title', 'content_rating', 'directors','actors']]

#valores nulos
print("****** VALORES NULOS ******")
print("Content Rating Nulos: ", df['content_rating'].isnull().sum())
print("Directors Nulos: ", df['directors'].isnull().sum())
print("Actors Nulos: ", df['actors'].isnull().sum())

# eliminar filas con valores nulos 
df.dropna(subset=['directors'], inplace=True)
df.dropna(subset=['actors'], inplace=True)

#valores nulos
print("****** VALORES NULOS ******")
print("Content Rating Nulos: ", df['content_rating'].isnull().sum())
print("Directors Nulos: ", df['directors'].isnull().sum())
print("Actors Nulos: ", df['actors'].isnull().sum())

df.to_csv('rotten_tomatoes_movies_cleaned.csv', index=False)