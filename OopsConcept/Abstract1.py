class Meal:
    def __cookRajma(self):
        print("Rajma Prepared")

    def __RumaliRoti(self):
        print("Rumali Roti Prepared")

    def __Salad(self):
        print("Salad Prepared")

    def __cookRice(self):
        print("Rice Prepared")

    def __Sweet(self):
        print("Sweet Prepared..")

    def cookMeal(self):
        self.__cookRajma()
        self.__RumaliRoti()
        self.__Salad()
        self.__cookRice()
        self.__Sweet()

if __name__ == "__main__":
    m = Meal()
    m.cookMeal()