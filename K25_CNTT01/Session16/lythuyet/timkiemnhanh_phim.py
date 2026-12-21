from __future__ import annotations

from dataclasses import dataclass


def normalize_key(value: str) -> str:
    """Chuẩn hóa khóa chuỗi để tra cứu không phân biệt hoa/thường và dư khoảng trắng."""
    return " ".join(value.strip().lower().split())


@dataclass(frozen=True)
class Movie:
    movie_id: str
    title: str
    director: str


class MovieHashTable:
    """Bảng băm đa chỉ mục hỗ trợ tra cứu nhanh theo mã, tên và đạo diễn."""

    def __init__(self) -> None:
        self.by_id: dict[str, Movie] = {}
        self.by_title: dict[str, list[Movie]] = {}
        self.by_director: dict[str, list[Movie]] = {}

    def add_movie(self, movie_id: str, title: str, director: str) -> Movie:
        norm_id = normalize_key(movie_id)
        norm_title = normalize_key(title)
        norm_director = normalize_key(director)

        # Nếu mã phim đã tồn tại, gỡ chỉ mục cũ trước khi ghi đè
        if norm_id in self.by_id:
            self.remove_movie(movie_id)

        movie = Movie(
            movie_id=movie_id.strip(),
            title=title.strip(),
            director=director.strip(),
        )

        self.by_id[norm_id] = movie
        self.by_title.setdefault(norm_title, []).append(movie)
        self.by_director.setdefault(norm_director, []).append(movie)
        return movie

    def remove_movie(self, movie_id: str) -> bool:
        norm_id = normalize_key(movie_id)
        movie = self.by_id.pop(norm_id, None)
        if movie is None:
            return False

        norm_title = normalize_key(movie.title)
        title_bucket = self.by_title.get(norm_title)
        if title_bucket:
            self.by_title[norm_title] = [m for m in title_bucket if m is not movie]
            if not self.by_title[norm_title]:
                del self.by_title[norm_title]

        norm_director = normalize_key(movie.director)
        director_bucket = self.by_director.get(norm_director)
        if director_bucket:
            self.by_director[norm_director] = [
                m for m in director_bucket if m is not movie
            ]
            if not self.by_director[norm_director]:
                del self.by_director[norm_director]

        return True

    # 1. Tìm kiếm theo mã bộ phim -> O(1) trung bình
    def search_by_id(self, movie_id: str) -> Movie | None:
        return self.by_id.get(normalize_key(movie_id))

    # 2. Tìm kiếm theo tên bộ phim -> O(1) trung bình
    def search_by_title(self, title: str) -> list[Movie]:
        return list(self.by_title.get(normalize_key(title), []))

    # 3. Tìm kiếm theo đạo diễn -> O(1) trung bình
    def search_by_director(self, director: str) -> list[Movie]:
        return list(self.by_director.get(normalize_key(director), []))


if __name__ == "__main__":
    catalog = MovieHashTable()
    catalog.add_movie("M01", "Inception", "Christopher Nolan")
    catalog.add_movie("M02", "Interstellar", "Christopher Nolan")
    catalog.add_movie("M03", "Parasite", "Bong Joon-ho")
    catalog.add_movie("M04", "Oldboy", "Park Chan-wook")

    print("1. Theo mã M02:", catalog.search_by_id("m02"))
    print("2. Theo tên 'inception':", catalog.search_by_title("inception"))
    print("3. Theo đạo diễn 'Christopher Nolan':", catalog.search_by_director("Christopher Nolan"))