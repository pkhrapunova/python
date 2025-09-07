#Храпунова лаба 8 Вариант Кино
#Задание 2. Расширить функциональность базового класса с помощью трёх дочерних классов. 
# Дочерние классы должны содержать:
# 1)Локальные свойства (каждый дочерний класс должен иметь хотя бы одно свойство, отличающее от других свойств дочерних классов) 
# 2)Переопределение методов базового класса
# 3)Делегирование
# 4)Абстрактные методы (имитацию поведения абстрактных методов)

# Дополнительно:
# 1)Установить значения свойств по умолчанию;
# 2)Выполнить проверку корректности передаваемых данных;
# 3)Отобразить свойства объектов класса (минимум 6) с помощью разработанного метода

# Храпунова Лабораторная работа №8
# Вариант: Кино
# Задание 1: Описание класса
# Задание 2: Расширение с помощью дочерних классов

class Movie:
    genres = ["Action", "Comedy", "Drama", "Sci-Fi", "Horror"]
    countries = ["USA", "UK", "France", "Japan", "Russia"]

    def __init__(self, title="Без названия", director="Неизвестен", duration=90, genre="Drama", country="USA"):
        self.__title = title
        self.__director = director
        self.__duration = duration
        self.__genre = genre if genre in Movie.genres else "Drama"
        self.__country = country if country in Movie.countries else "USA"

    def get_description(self):
        return f"'{self.__title}', реж. {self.__director} ({self.__country}), жанр: {self.__genre}, длительность: {self.__duration} мин."

    def display_info(self):
        print("Фильм:", self.get_description())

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

    # Абстрактный метод (имитация)
    def perform_action(self):
        raise NotImplementedError("Этот метод должен быть переопределен в подклассе")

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
    def title(self, value):
        if isinstance(value, str) and value.strip():
            self.__title = value

    @property
    def director(self):
        return self.__director

    @director.setter
    def director(self, value):
        if isinstance(value, str) and value.strip():
            self.__director = value

    @property
    def duration(self):
        return self.__duration

    @duration.setter
    def duration(self, value):
        if isinstance(value, int) and value > 0:
            self.__duration = value


class AnimatedMovie(Movie):
    def __init__(self, title, director, duration, genre, country, target_age="Дети"):
        super().__init__(title, director, duration, genre, country)
        self.target_age = target_age

    def get_description(self):
        base = super().get_description()
        return f"{base} (Анимация, Возраст: {self.target_age})"

    def perform_action(self):
        print("Показывается анимационный фильм с весёлыми персонажами.")


class DocumentaryMovie(Movie):
    def __init__(self, title, director, duration, genre, country, subject="Наука"):
        super().__init__(title, director, duration, genre, country)
        self.subject = subject

    def get_description(self):
        base = super().get_description()
        return f"{base} (Документальный фильм, Тема: {self.subject})"

    def perform_action(self):
        print(f"Документальный фильм о : {self.subject}.")


class FeatureFilm(Movie):
    def __init__(self, title, director, duration, genre, country, budget=1000000):
        super().__init__(title, director, duration, genre, country)
        if budget <= 0:
            raise ValueError("Бюджет должен быть положительным числом")
        self.budget = budget

    def get_description(self):
        base = super().get_description()
        return f"{base} (Художественный фильм, Бюджет: ${self.budget})"

    def perform_action(self):
        print(f"Художественный фильм с бюджетом ${self.budget} — в прокате.")


if __name__ == "__main__":
    films = [
        AnimatedMovie("Корпорация монстров", "Пит Доктер", 92, "Comedy", "USA", "6+"),
        DocumentaryMovie("Космос", "Карл Саган", 60, "Drama", "USA", "Астрономия"),
        FeatureFilm("Титаник", "Джеймс Кэмерон", 195, "Drama", "USA", 200000000)
    ]

    for film in films:
        film.display_info()
        print(film.get_break_recommendation())
        print("Длительность в часах:", Movie.convert_minutes_to_hours(film.duration))
        film.perform_action()
        print("-" * 60)
