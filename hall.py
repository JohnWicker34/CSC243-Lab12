class Hall:
    def __init__(self, name, seats):
        self.name = name
        self.__seats = seats

    def get_seats(self):
        return self.__seats

    def __has_seats(self):
        if Hall.get_seats(self) > 0:
            return True
        else:
            return False

    def has_seats(self):
        return self.__seats > 0

    def set_seats(self, n):
        if  0 <= n <= 100:
            self.__seats = n
        else:
            print("Invalid seats.")

    def __str__(self):
        return f"Hall {self.name}: {self.__seats} seats" 

def main():
    ...


if __name__ == "__main__":
    main()
