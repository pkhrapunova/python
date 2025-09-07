#Храпунова лаба 8 Вариант Кино
#Задание 1. Для предметной области описать класс (по вариантам). 
# В классе необходимо:
# 1)Создать (минимум 2) атрибута класса.
# 2)Объявить инициализатор класса ((минимум 3) атрибута экземпляра класса);
# 3)Объявить методы класса и статический метод;
# 4)Создать приватный метод для вычисления чего-либо;
# 5)Объявить интерфейсные методы в соответствии с приватными атрибутами:
# в виде геттеров и сеттеров;
# в виде декоратора;

class Movie:
    genres = ["Action", "Comedy", "Drama", "Sci-Fi", "Horror"]
    countries = ["USA", "UK", "France", "Japan", "Russia"]

    def __init__(self, title, director, duration, genre, country):
        if genre not in Movie.genres:
            raise ValueError(f"Жанр '{genre}' недопустим. Доступные: {Movie.genres}")
        if country not in Movie.countries:
            raise ValueError(f"Страна '{country}' недопустима. Доступные: {Movie.countries}")

        self.__title = title
        self.__director = director
        self.__duration = duration  
        self.__genre = genre
        self.__country = country
 
    @staticmethod
    def show_available_genres():
        return f"Доступные жанры: {', '.join(Movie.genres)}"

    @staticmethod
    def show_available_countries():
        return f"Доступные страны: {', '.join(Movie.countries)}"

    def get_description(self):
        return f"Фильм '{self.__title}' режиссёра {self.__director}, длительность: {self.__duration} мин."

    def is_long_movie(self):
        return self.__duration > 120

    @staticmethod
    def convert_minutes_to_hours(minutes):
        hours = minutes // 60
        mins = minutes % 60
        return f"{hours} ч {mins} мин"

    def __calculate_comfortable_breaks(self):
        return max(1, self.__duration // 50)
    def get_break_recommendation(self):
        breaks = self.__calculate_comfortable_breaks()
        return f"Рекомендуется сделать {breaks} перерыв(а/ов) во время просмотра."



    def get_title(self):
        return self.__title

    def set_title(self, new_title):
        if isinstance(new_title, str) and new_title.strip():
            self.__title = new_title

    def get_director(self):
        return self.__director

    def set_director(self, new_director):
        if isinstance(new_director, str) and new_director.strip():
            self.__director = new_director

    def get_duration(self):
        return self.__duration

    def set_duration(self, new_duration):
        if isinstance(new_duration, int) and new_duration > 0:
            self.__duration = new_duration


    @property
    def title(self):
        return self.__title

    @title.setter
    def title(self, new_title):
        if isinstance(new_title, str) and new_title.strip():
            self.__title = new_title

    @property
    def director(self):
        return self.__director

    @director.setter
    def director(self, new_director):
        if isinstance(new_director, str) and new_director.strip():
            self.__director = new_director

    @property
    def duration(self):
        return self.__duration

    @duration.setter
    def duration(self, value):
        if isinstance(value, int) and value > 0:
            self.__duration = value

    @property
    def genre(self):
        return self.__genre

    @genre.setter
    def genre(self, new_genre):
        if new_genre in Movie.genres:
            self.__genre = new_genre

    @property
    def country(self):
        return self.__country

    @country.setter
    def country(self, new_country):
        if new_country in Movie.countries:
            self.__country = new_country




movie = Movie("Начало", "Кристофер Нолан", 148,"Sci-Fi", "USA")

print(movie.get_description())  
print("Это длинный фильм?", movie.is_long_movie())  
print("В часах:", Movie.convert_minutes_to_hours(movie.duration))  
print(movie.get_break_recommendation())

movie.set_title("Интерстеллар")
print("Новое название:", movie.get_title())


movie.duration = 165
print("Новая длительность:", movie.duration)

print(movie.get_description())
print(Movie.show_available_genres())
print(Movie.show_available_countries())
