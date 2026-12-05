import os
import requests
import streamlit as st

st.set_page_config(page_title='Movies', layout='wide',page_icon='🎥')
st.title('🎥 Movies')

with st.sidebar:
    st.header('API configuration')
    api_url=st.text_input('FastAPI base URL',value='host="127.0.0.1:8000')

    operation = st.radio(
        'Operation',
        ['View all Movie', 'Find movie', 'Add Movie', 'Update Movie', 'Delete Movie']
    )

    def api_request(method, endpoint, payload=None):
        if not api_url:
            st.error("Please enter the FastAPI base URL in the sidebar.")
            return False,None

        response = requests.request(method, url=f"{api_url}{endpoint}", json=payload)

        try:
            data=response.json()
        except ValueError as e:
            data=response.text
        return True,data

def movie_fields(prefix):
    title = st.text_input("Title", key=f"{prefix}_title")
    director = st.text_input("Director", key=f"{prefix}_director")
    genre = st.text_input("Genre", key=f"{prefix}_genre")
    year = st.number_input("Year of Release", key=f"{prefix}_year", min_value=1995, max_value=2026, value=2021, step=1,)

    return {'title': title.strip(), 'director': director.strip(), 'genre': genre.strip(), 'year_of_release': int(year),}

def is_valid_movie(payload):
    if not all(payload[field] for field in ('title','genre', 'director', 'year_of_release')):
        st.warning("All fields are mandatory to fill")
        return False
    else:
        return True


if operation=='View all Movie':
    st.subheader("View all Movies")
    st.button("Refresh")
    with st.spinner("Loading movies..."):
        success, movies = api_request("GET", "/movies/")
        if success:
            if not movies:
                st.info("No movies found.")
            else:
                st.dataframe(movies, use_container_width=True, hide_index=True)
                st.caption(f"{len(movies)} movies found.")

elif operation=='Find movie':
    st.subheader("Find Movie by ID")
    with st.form("find_movie_form"):
        movie_id = st.number_input("Movie ID", min_value=1, step=1,key='movie_id_field')

        submitted = st.form_submit_button("Find Movie")
        if submitted:
            success,movie=api_request("GET", f"/movie/{int(movie_id)}")
            if success:
                if movie is None:
                    st.info("No movies found with this id.")
                else:
                    st.dataframe(data=[movie],use_container_width=True, hide_index=True)

elif operation=="Add a Movie":
    st.subheader("Add a Movie")
    with st.form("add_movie_form"):
        payload = movie_fields(prefix="add")
        submitted = st.form_submit_button("Create Movie")

        if submitted and is_valid_movie(payload):
            if is_valid_movie(payload):
                success, result = api_request("POST", "/movie/", payload=payload)
                if success:
                    st.success(f"New movies with ID{int(result)} created successfully")

elif operation=='Update Movie':
        st.subheader("Update a movie")

        st.caption("Enter the movie Id and all replacement values")
        with st.form("update_movie_form"):
            movie_id = st.number_input("Movie ID", min_value=1, step=1,key='update_movie_id')
            payload = movie_fields('update')
            submitted = st.form_submit_button("Update Movie")

        if submitted and is_valid_movie(payload):
            payload['id'] = int(movie_id)

            success, result = api_request("PUT", f"/movies/{payload[id]}", payload=payload)
            if success:
                st.success(result)
            else:
                st.warning("Something went wrong!")

elif operation=='Delete Movie':
    st.subheader("Delete a movie")

    with st.form("delete_movie_form"):
        movie_id = st.number_input("Movie ID", min_value=1, step=1,key='delete_movie_id')
        confirm=st.checkbox("Confirm deletion")
        submitted = st.form_submit_button("Delete Movie")

        if submitted and confirm:
            success, result = api_request("DELETE", f"/movie/{int(movie_id)}",)
            if success:
                st.success(result)
            else:
                st.warning("Something went wrong!")

