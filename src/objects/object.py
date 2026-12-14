from abc import abstractclassmethod, abstractmethod, ABC


class Object(ABC):
    @abstractmethod
    def draw(self, screen, square_width: int):
        pass
