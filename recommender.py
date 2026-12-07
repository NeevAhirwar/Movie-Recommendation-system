import pandas as pd 

movies = pd.read_csv('movies.csv')        # Loads the movie data from a CSV file into a pandas DataFrame.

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


combined = movies['genre'] + " " + movies['overview']          # Combines the 'genre' and 'overview' columns into a single string for each movie, which can be useful for text-based analysis or recommendations.
print(combined.head())

#------Assigning the combined column to a new column in the DataFrame for further analysis or processing.-----------------

movies['tags']= combined

print(movies[['genre', 'title', 'overview', 'tags']].head())