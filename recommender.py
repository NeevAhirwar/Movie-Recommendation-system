import pandas as pd 

movies = pd.read_csv('movies.csv')        # Loads the movie data from a CSV file into a pandas DataFrame.
movies = movies.fillna(" ")              # Will make the system to easily neglect the blank columns as string. 

released_movies = movies[
    movies["release_status"].str.lower() == "released"
].copy()

upcoming_movies = movies[
    movies["release_status"].str.lower() == "upcoming"
].copy()

print(movies.head())                      # Prints the first few(5) rows of the DataFrame to give an overview of the data.

print("\nDataset shape:")                 # Display dataset information 
print(movies.shape)

print("\nColumn Names:")                  # Display column names
print(movies.columns.tolist())

print("\nMissing Values:")                # Display the count of missing values in each column 
print(movies.isnull().sum())


print("\nDuplicated Movies:")             # Display the count of duplicated rows in the DataFrame
print(movies.duplicated().sum())

movies = movies.drop_duplicates()         # Removes any duplicated rows from the DataFrame to ensure data integrity.

print("\nMovies.shape")                   # Display the shape of the DataFrame after removing duplicates
print(movies.shape)


movies.columns = movies.columns.str.strip()                # Strips any leading or trailing whitespace from the column names to avoid potential issues with column access.

print("\nColumns name after stripping whitespaces:")          # Display the column names after stripping whitespace
print(movies.columns.tolist())

# Check for missing values in text columns

print("\nMissing Values after dropping duplicates:")                # Display the count of missing values in each column after removing duplicates
print(movies.isnull().sum())

text_columns = ['genre', 'overview','language','industry']                # Defines a list of columns that are expected to contain text data. 

for column in text_columns:
    if column in movies.columns:
       movies[column] = movies[column].fillna("")                    # Fills any missing values in the specified text columns with an empty string to ensure that there are no NaN values in these columns.

print ("\nMissing Values after filling missing values in text columns:")                # Display the count of missing values in each column after filling missing values in text columns.
print(movies.isnull().sum())


# ------------------Starting of the EDA (Exploratory Data Analysis) process------------------ 


print("Display how many movies belong to which industry ")                      # Checks the distribution of movies across different industries (e.g., Bollywood, Hollywood) by counting the occurrences of each unique value in the 'industry' column.
print(movies['industry'].value_counts())

print("\nDisplay the mean, maximum, and minimum values of rating of movies  ")                   # Calculates and displays the average rating of all movies in the dataset by computing the mean of the 'rating' column.
print(movies['rating'].mean())
print(movies['rating'].max())                                            # Displays the highest rating value among all movies in the dataset by finding the maximum value in the 'rating' column.
print(movies['rating'].min())    

print(movies['release_year'].min())                              # Displays the earliest release year among all movies in the dataset by finding the minimum value in the 'release_year' column.
print(movies['release_year'].max())                            # Displays the latest release year among all movies in the dataset by finding the maximum value in the 'release_year' column.

print("\nthe how frequently each genre appears in the dataset")                   # Checks the distribution of movies across different genres by counting the occurrences of each unique value in the 'genre' column.
print(movies['genre'].value_counts())                                            # Displays the count of movies for each unique genre.

print(movies.shape) 
print(movies.head())
print(movies.tail())


#-------Understanding data types of each column in the dataset-----------------


movies.info()                        # Displays a concise summary of the DataFrame, including the data types of each column, the number of non-null entries, and memory usage.


combined = released_movies['genre'] + " " + released_movies['overview']          # Combines the 'genre' and 'overview' columns into a single string for each movie, which can be useful for text-based analysis or recommendations.
print(combined.head())

#------Assigning the combined column to a new column in the DataFrame for further analysis or processing.-----------------

released_movies['tags']= combined

print(released_movies[['genre', 'title', 'overview', 'tags']].head())


#-----------------Starting of TF-IDF Vectorization-----------------

from sklearn.feature_extraction.text import TfidfVectorizer

tfidf = TfidfVectorizer()                          # Creates an instance of the TfidfVectorizer class, which will be used to convert the text data in the 'tags' column into a matrix of TF-IDF features. This is a common technique in natural language processing to quantify the importance of words in documents.
tfidf_martix = tfidf.fit_transform(released_movies['tags'])               # Fits the TF-IDF vectorizer to the 'tags' column of the DataFrame and transforms the text data into a sparse matrix of TF-IDF features. Each row corresponds to a movie, and each column corresponds to a unique word in the combined text data.

print(tfidf_martix.shape)


#-----------------Starting of Cosine Similarity-----------------

from sklearn.metrics.pairwise import cosine_similarity

similarity = cosine_similarity(tfidf_martix)                    # Computes the cosine similarity between all pairs of movies based on their TF-IDF feature vectors. The result is a square matrix where each entry (i, j) represents the similarity between movie i and movie j.
# print(similarity)

#   similarity_indices =similarity[0].argsort()[::-1]              # Sorts the indices of the movies based on their similarity to the first movie (movie at index 0) in descending order. The argsort() function returns the indices that would sort the array, and [::-1] reverses the order to get descending similarity.
#   print(similarity_indices)                                           # Prints the indices of the movies sorted by their similarity to the first movie (movie at index 0). The argsort() function returns the indices that would sort the array, and [::-1] reverses the order to get descending similarity.
#   similarity_indices = similarity_indices[similarity_indices != 0]           # Removes the index of the movie itself (which would have a similarity of 1) from the list of similarity indices, leaving only the indices of other movies sorted by their similarity to the first movie.     


# -----------Printing top 5 movies or index after removing the selected one-----------------------

# top_indices = similarity_indices[:5]
# print(top_indices)

# recommended_movies = movies.iloc[top_indices]['title']                # iloc used to convert the index into the title name again 
# print(recommended_movies)


# -------------------Now for the each selescted movies by user-------------

#condition = movies['title'] == selected_movie
#matching_movie = movies[condition]
#movie_index = matching_movie.index[0]

def recommend_movies(selected_movie):

    # Check whether movie exists

    # Find the movie index

    # Calculate and sort similarity scores

    # Select top 5 movies

    # Return recommendations 

    # selected_movie = input("Enter the movie name: ")                       # It will ask for input for movie name 
 if selected_movie in movies['title'].str.strip().str.lower().values:                           # if-else condition                   
  print("Movie Found! ")  
  movie_index = movies[movies['title'].str.strip().str.lower() == selected_movie].index[0]      #                

  similarity_indices = similarity[movie_index].argsort()[::-1]
  similarity_indices = similarity_indices[similarity_indices != movie_index]

  top_indices = similarity_indices[:5]
  print(top_indices)

  recommended_movies = movies.iloc[top_indices]['title']                # iloc used to convert the index into the title name again 
  return(recommended_movies).tolist()
                                               #  if true than move to similarity other wise not found 
 else:
   return("Movie not found! ")
    
   


# movie_index = movies[movies['title'] == selected_movie].index[0]                   

# similarity_indices = similarity[movie_index].argsort()[::-1]
# similarity_indices = similarity_indices[similarity_indices != movie_index]

#-----------Printing top 5 movies or index after selected_movies by user-------------

# top_indices = similarity_indices[:5]
# print(top_indices)

# recommended_movies = movies.iloc[top_indices]['title']                # iloc used to convert the index into the title name again 
# print(recommended_movies)

#if selected_movie in movies['title'].values:
#  print("Movie Found: ")
#else:
#  print("Movie not found! ")

selected_movie = input("Enter movie name: ").strip().lower()            # Ask for input of movies name 
print(recommend_movies(selected_movie))                    # Will follow the whole recommendation function by it self  



print("\nUpcoming Movies:")
print(upcoming_movies[["title", "release_status", "release_date"]])