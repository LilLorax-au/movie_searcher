from typing import Any


class Movie:
    class _Node:
        def __init__(self, data: Any, parent: Movie):
            self.data = data
            self.parent = parent

        # This group of methods allows basic equivalent checks against the node by overriding object methods
        def __eq__(self, other):
            if isinstance(other, Movie._Node):
                return self.data == other.data
            return self.data == other

        def __gt__(self, other):
            if isinstance(other, Movie._Node):
                return self.data > other.data
            return self.data > other

        def __lt__(self, other):
            if isinstance(other, Movie._Node):
                return self.data < other.data
            return self.data < other

        def __ge__(self, other):
            if isinstance(other, Movie._Node):
                return self.data >= other.data
            return self.data >= other

        def __le__(self, other):
            if isinstance(other, Movie._Node):
                return self.data <= other.data
            return self.data <= other

        def __str__(self):
            return str(self.data)



    def __init__(self,
                 movie_id: int = None,
                 movie_type: str = None,
                 title: str = None,
                 director: str = None,
                 release_year: int = None,
                 p_rating: str = None,
                 duration: str = None,
                 genre: str = None,
                 rating: float = 0,
                 rating_count: int = 0,):
        self.movie_id = self._Node(movie_id, self)
        self.movie_type = self._Node(movie_type, self)
        self.title = self._Node(title, self)
        self.director = self._Node(director, self)
        self.release_year = self._Node(release_year, self)
        self.p_rating = self._Node(p_rating, self)
        self.duration = self._Node(duration, self)
        self.genre = self._Node(genre, self)
        self.__rating = self._Node(rating, self)
        self.__rating_count = self._Node(rating_count, self)

    def add_rating(self, rating: int) -> None:
        if 0 > rating > 5:
            raise ValueError
        # Increment counter first, can help avoid 0 division error
        self.__rating_count.data += 1
        # Check if any ratings yet exist
        if self.__rating is None or self.__rating == 0:
            self.__rating = self._Node(rating, self)
        else:
            # reverse avg, add in new rating and then find new avg
            new_avg = ((self.__rating.data * (self.__rating_count.data - 1)) + rating) / self.__rating_count.data
            self.__rating = self._Node(new_avg, self)

    def get_rating(self):
        return self.__rating

    def __str__(self):
        return (f"ID: {self.movie_id}\n"
                f"Type: {self.movie_type}\n"
                f"Title: {self.title}\n"
                f"Director: {self.director}\n"
                f"Release_year: {self.release_year}\n"
                f"Parental Rating: {self.p_rating}\n"
                f"Duration: {self.duration}\n"
                f"Genre: {self.genre}\n"
                f"Rating: {self.__rating}/5\n")
