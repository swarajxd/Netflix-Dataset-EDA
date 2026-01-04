import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"I:\data sci\WEEK2\mymoviedb.csv", lineterminator="\n")

# Exploration Summary
# we have a dataframe consisting of 9827 rows and 9 columns.
# our dataset looks a bit tidy with no NaNs nor duplicated values.
# Release_Date column needs to be casted into date time and to extract only the year value.
# Overview, Original_Languege and Poster-Url wouldn't be so useful during analysis, so we'll drop them..
# there is noticable outliers in Popularity column
# Vote Average bettter be categorised for proper analysis.
# Genre column has comma saperated values and white spaces that needs to be handled and casted into category. Exploration Summary

#getting only year of release as int
df['Release_Date'] = pd.to_datetime(df['Release_Date'], errors='coerce')
df['Release_Date'] = df['Release_Date'].dt.year

#removing unwanted coloumns
cols = ['Overview', 'Original_Language', 'Poster_Url']
df.drop(cols, axis=1, inplace=True)

def categorize_col(df, col, labels):
    desc = df[col].describe()

    edges = [
        desc['min'],
        desc['25%'],
        desc['50%'],
        desc['75%'],
        desc['max']
    ]

    df[col] = pd.cut(
        df[col],
        bins=edges,
        labels=labels,
        duplicates='drop'
    )
    return df

labels = ['not_popular', 'below_avg', 'average', 'popular']
df = categorize_col(df, 'Vote_Average', labels)

df['Vote_Average'].unique()
df['Vote_Average'].value_counts()

df.dropna(inplace=True)
df.isna().sum()

df['Genre'] = df['Genre'].str.split(', ')
df = df.explode('Genre').reset_index(drop=True)

#castin col into category
df['Genre'] = df['Genre'].astype('category')
df['Genre'].dtypes

print(df.head())

sns.set_style('whitegrid')
df['Genre'].describe()

g = sns.catplot(
    y='Genre',
    data=df,
    kind='count',
    order=df['Genre'].value_counts().index,
    color='#4237f5'
)

g.fig.suptitle('Genre Column Distribution')
plt.show()
