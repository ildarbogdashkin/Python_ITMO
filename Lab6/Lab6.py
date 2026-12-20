class Building:

    def __init__(self, S, cost_1_metres, people):
        self.S = S # площадь
        self.cost_1_metres = cost_1_metres # цена на 1 кв. метр
        self.people = people # количество людей

    def price(self): # считает цену всего дома
        return self.S * self.cost_1_metres

    def cost_per_people(self): # считает цену на 1 человека
        return self.price() / self.people

    def __lt__(self, other): # сравнивает площади двух зданий или одного здания и конкретного значения площади
        if isinstance(other, Building): # проверка на совпадение классов объектов
            return self.S < other.S
        else:
            return self.S < other


class CityHouse(Building):
    def __init__(self, S, cost_1_metres, people, apartments):
        super().__init__(S, cost_1_metres, people)
        self.apartments = apartments # количество квартир

    def cost_per_apartment(self):
        return self.price() / self.apartments # считает среднюю цену на 1 квартиру

class VillageHouse(Building):
    def __init__(self, S, cost_1_metres, people, village_size):
        super().__init__(S, cost_1_metres, people)
        self.village_size = village_size # площадь деревни

    def part_of_village(self):
        return f"{self.S / self.village_size * 100}%" # считает занимаемую площадь дома в процентах

house1 = CityHouse(100, 5, 50, 10)
house2 = VillageHouse(10, 5, 4, 200)

print(house1.price())
print(house1.cost_per_people())
print(house1.cost_per_apartment())

print(house2.price())
print(house2.cost_per_people())
print(house2.part_of_village())

print(house2 < house1)
print(house2 < 5)