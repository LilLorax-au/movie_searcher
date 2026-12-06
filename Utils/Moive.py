from typing import Any


class Movie:
    class _Node:
        def __init__(self, data: Any, parent: Movie):
            self.data = data
            self.parent = parent

    def __init__(self,
                 movie_id: int,
                 movie_type: str,
                 title: str,
                 director: str,
                 release_year: int,
                 p_rating: str,
                 duration: str,
                 genre: str,):
        self.movie_id = self._Node(movie_id, self)
        self.movie_type = self._Node(movie_type, self)
        self.title = self._Node(title, self)
        self.director = self._Node(director, self)
        self.release_year = self._Node(release_year, self)
        self.p_rating = self._Node(p_rating, self)
        self.duration = self._Node(duration, self)
        self.genre = self._Node(genre, self)

