class Sandwich:
    def __init__(self, slices:int, ingredients:list):   
        self.slices = slices
        self.ingredients = ingredients
        self.toasted = False
        self.burnt = False
        self.validate()
    
    def toast(self):
        if self.toasted == False:
            self.toasted = True
        else:
            self.burnt = True
    def add_ingredient(self, new_ingredient):
        if type(new_ingredient) != str:
            raise ValueError("no!" + str(new_ingredient))
        self.ingredients.append(new_ingredient)
    
    def remove_ingredient(self, remove_ingredient):
        self.ingredients.remove(remove_ingredient)
    
    def validate(self):
        if type(self.slices) != int or self.slices<1 or self.slices>3:
            raise ValueError("Invalid slices")
        if len(self.ingredients)<1 or len(self.ingredients) > 8:
            raise ValueError ("invalid ingredient")
        for ingredient in self.ingredients:
            if type(ingredient) != str:
                raise ValueError("invalid ingredient" + str(ingredient))

A = Sandwich(2,["tomato","ham"])

A.toast()
A.add_ingredient("egg")
print(A.ingredients)
A.remove_ingredient("egg")
print(A.ingredients)
print(A.toasted)