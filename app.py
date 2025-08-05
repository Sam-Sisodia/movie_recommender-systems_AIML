import streamlit as st 
import pickle
import pandas as pd

movie_list = pickle.load(open('movie_dict.pkl','rb'))
movies = pd.DataFrame(movie_list)

similarity= pickle.load(open('similarity.pkl','rb'))


def recommend(movie):
    try:
        movie_index = movies [movies['title'] == movie].index[0]
        distance = similarity[movie_index]
        movlie_list = sorted(list(enumerate(distance)), reverse  = True,key = lambda x : x[1])[1:6]
        
        recommnadations = []
        
        for i in movlie_list:
          movie_id = i 
          #fetch poster 
          
          recommnadations.append(movies.iloc[i[0]].title)
        return recommnadations

    
    except Exception as e:
        return "no movie found"



st.title('Movie Recommender System')

slected_movie_name = st.selectbox("Select the movie for getting similar Movies",movies["title"].values)

if st.button("Recommend"):
  result = recommend(slected_movie_name)
  for i in result:
    st.write(i)
  