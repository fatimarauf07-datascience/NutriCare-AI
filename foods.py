# Approximate illustrative values per serving; not a substitute for a verified nutrition database.
def food(name, serving, kcal, protein, carbs, fat, fiber, category, slot, vegetarian=True, vegan=False,
         budget="Economical", tags=None, high_sodium=False, high_saturated_fat=False):
    return {"name":name,"serving":serving,"calories":kcal,"protein":protein,"carbs":carbs,"fat":fat,
            "fiber":fiber,"category":category,"slot":slot,"vegetarian":vegetarian,"vegan":vegan,
            "budget":budget,"tags":tags or [],"high_sodium":high_sodium,"high_saturated_fat":high_saturated_fat}

FOOD_DATABASE = [
 food("Oats with milk","1 bowl",250,10,38,7,5,"Grains","Breakfast",True,False),
 food("Vegetable omelette","2 eggs + vegetables",220,15,5,15,2,"Protein","Breakfast",True,False,tags=["egg"]),
 food("Besan chilla","2 medium",240,12,30,8,6,"Pakistani","Breakfast",True,True),
 food("Plain yogurt with fruit","1 bowl",180,8,28,4,3,"Dairy","Breakfast",True,False,tags=["dairy"]),
 food("Whole-wheat toast with peanut butter","2 slices + 1 tbsp",260,10,32,11,5,"Grains","Breakfast",True,True,tags=["peanut"]),
 food("Daal with chapati","1 cup daal + 1 chapati",360,18,58,7,12,"Pakistani","Lunch",True,True),
 food("Chicken with brown rice","1 serving",430,32,52,10,4,"Pakistani","Lunch",False,False,tags=["chicken"]),
 food("Chana salad","1 bowl",290,14,42,7,11,"Pakistani","Lunch",True,True),
 food("Grilled fish with vegetables","1 serving",390,32,20,18,6,"Protein","Lunch",False,False,tags=["fish"],budget="Moderate"),
 food("Vegetable pulao with raita","1 plate",410,12,66,10,6,"Pakistani","Lunch",True,False),
 food("Apple","1 medium",95,0,25,0,4,"Fruit","Snack",True,True),
 food("Roasted chana","30 g",120,6,18,2,5,"Snack","Snack",True,True),
 food("Plain yogurt","150 g",100,6,8,4,0,"Dairy","Snack",True,False,tags=["dairy"]),
 food("Banana","1 medium",105,1,27,0,3,"Fruit","Snack",True,True),
 food("Almonds","15 g",87,3,3,8,2,"Snack","Snack",True,True,tags=["almond"],budget="Moderate"),
 food("Chicken tikka with roti","1 serving",420,35,42,12,5,"Pakistani","Dinner",False,False,tags=["chicken"]),
 food("Mixed vegetable curry with chapati","1 serving",340,9,52,10,9,"Pakistani","Dinner",True,True),
 food("Moong daal khichdi","1 bowl",330,13,55,6,8,"Pakistani","Dinner",True,True),
 food("Baked fish with salad","1 serving",360,30,18,16,5,"Protein","Dinner",False,False,tags=["fish"],budget="Moderate"),
 food("Tofu and vegetable stir-fry","1 serving",320,18,25,15,7,"International","Dinner",True,True,budget="Flexible",tags=["soy"]),
 food("Lentil soup with wholegrain bread","1 bowl + 1 slice",310,16,48,6,10,"International","Dinner",True,True),
]
