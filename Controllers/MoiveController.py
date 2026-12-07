from heapq import merge

from Utils import Movie
from Utils import BinarySearchTree as BTS

class MovieController:
    def __init__(self):
        pass

    @staticmethod
    def search_movie_title(
                    title: str,
                    movies: dict[str, Movie]
                    ):
        try:
            movie_title = movies[title]
        except KeyError:
            return None
        return movie_title

    @staticmethod
    def search_movie_id_BTS(
            movie_id: int,
            movies: BTS
    ):
        """Return movie if found else return None"""
        result = movies.seek(movie_id, movies.root)
        if result is not None:
            return result.value
        else:
            return None

    @staticmethod
    def search_movie_id_linear(
            movie_id: int,
            movies: list[Movie]
    ):
        """Return movie if found else return None"""
        for movie in movies:
            if movie.movie_id.data == movie_id:
                return movie
        return None

    @staticmethod
    def search_movie_id_binary(
            movie_id: int,
            movies: list[Movie]
    ):
        """Return movie if found else return None, list must be ordered"""
        left = 0
        right = len(movies) - 1

        while left <= right:
            mid = (left + right) // 2

            if movies[mid].movie_id == movie_id:
                return movies[mid]
            if movies[mid].movie_id < movie_id:
                left = mid + 1
            else:
                right = mid - 1
        return None

    @staticmethod
    def sort_movies_id(
            movies: list[Movie],
    ):
        """Sort movie list using build in list method, uses ascending"""
        movies.sort(key=lambda movie: movie.movie_id.data)
        return movies

    @staticmethod
    def get_sorted_list(
            movies: BTS
    ):
        """Returns sorted list based on BTS inorder traversal, naturally ascending order"""
        return movies.in_order([], movies.root)


    def sort_movies_merge_id(
            self,
            movies: list[Movie]
    ):
        """Returns sorted list using merge sort"""
        if len(movies) <= 1:
            return movies
        mid = len(movies) // 2
        left = self.sort_movies_merge_id(movies[:mid])
        right = self.sort_movies_merge_id(movies[mid:])

        return self.merge_movies(left, right)

    def merge_movies(self, left, right):
        """Returns sorted list using merge sort"""
        result = []
        i, j = 0, 0
        # Compare elements from both and add smaller one to the result
        while i < len(left) and j < len(right):
            if left[i].movie_id <= right[j].movie_id:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        # Add remaining elements from the left
        while i < len(left):
            result.append(left[i])
            i += 1
        # Add remining from the right
        while j < len(right):
            result.append(right[j])
            j += 1
        return result

    @staticmethod
    def sort_movies_year(
            movies: list[Movie],
    ):
        """Returns sorted list of movies based on year"""
        return movies.sort(key=lambda movie: movie.release_year.data)

    @staticmethod
    def sort_movies_rating(
            movies: list[Movie],
    ):
        """Returns sorted list of movies based on rating"""
        return movies.sort(key=lambda movie: movie.p_rating.data)

    @staticmethod
    def filter_movies_genre(
            movies: list[Movie],
            genres: list[str]
    ):
        """Returns filtered list of movies based on genre"""
        genre_set = set(genres)

        filtered_movies = []
        for movie in movies:
            if movie.genre.data in genre_set:
                filtered_movies.append(movie)
        return filtered_movies

    @staticmethod
    def filter_movies_year(
            movies: list[Movie],
            years: list[int]
    ):
        """Returns filtered list of movies based on year"""
        year_set = set(years)
        filtered_movies = []
        for movie in movies:
            if movie.release_year.data in year_set:
                filtered_movies.append(movie)
        return filtered_movies

    @staticmethod
    def filter_movies_rating(
            movies: list[Movie],
            ratings: list[str]
    ):
        """Returns filtered list of movies based on rating"""
        rating_set = set(ratings)
        filtered_movies = []
        for movie in movies:
            if movie.p_rating.data in rating_set:
                filtered_movies.append(movie)
        return filtered_movies

    @staticmethod
    def filter_movies_view_rating(
            movies: list[Movie],
            lowest_rating: float
    ):
        """Returns filtered list of movies based on view rating"""
        filtered_movies = []
        for movie in movies:
            if movie.get_rating() >= lowest_rating:
                filtered_movies.append(movie)
        return filtered_movies

    @staticmethod
    def add_movie_to_list(
            movies: list[Movie],
            movie: Movie
    ):
        """Adds movie to list the end of the list"""
        movies.append(movie)

    @staticmethod
    def remove_movie_from_list(
            movies: list[Movie],
            movie: Movie
    ):
        """Removes movie from list"""
        movies.remove(movie)













