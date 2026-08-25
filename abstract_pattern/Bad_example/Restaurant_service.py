from south_indian import ( MeduVada, Dosa, Payasam ,)
from north_indian import ( PannerTikka, ButterChicken, GulabJamun, )
from chinese import (FriedRice, FortuneCookie, SpringRoll, )


class RestaurantService:
    def create_meal(self, cuisine_type: str):
        if cuisine_type == "north_indian":
            starter = PannerTikka()
            main_course = ButterChicken()
            desert = GulabJamun()

        elif cuisine_type == "south_indian":
            starter = MeduVada()
            main_course = Dosa()
            desert = Payasam()

        elif cuisine_type == "chinese":
            starter = SpringRoll()
            main_course = FriedRice()
            desert = FortuneCookie()

        else:
            print("Invalid Meal Type")
            return None

        starter.prepare_food()
        main_course.prepare_food()
        desert.prepare_food()




    