# * * * * * * * * * Dependenceies * * * * * * * * * * 
import random, argparse, pyperclip, requests, json, itertools, re

# * * * * * * * * * Global Variables * * * * * * * * * * 
dups_to_avoid = []
ingredients_to_use = []
no_ingredient = []
cold_veggie = False
meal_num = 3
choices = False
exotic = False
discovery_mode = False
add_component = False
display_best_ideas = False
#best_idea = ""

heating_methods = []
exotic_heating_methods = []
proteins = []
exotic_proteins = []
protein_division = []
vegetables = []
exotic_vegetables = []
carbohydrates = []
exotic_carbohydrates = []
flavoring_methods = []

data_dict = {}

# Hard-coded component lists
'''
heating_methods = ["baked",
"pan fried",
"air fried",
"roasted",
"seared",
"stewed",
"deep fried",
"boiled",
"steamed",
"sauteed",
"toasted",
"shish kabobed",
"broiled",
"flame-roasted",
"blackened",
"blanched",
"poached",
"grilled",
"barbecued",
"broasted",
"browned",
"charbroiled",
"karaaged",
"crock potted",
"pressure cooked",
"wok fried",
"smoked"]

exotic_heating_methods = ["microwaved",
"coddled",
"cured",
"twice-baked",
"flambeed",
"refried"]

proteins = ["beef",
"steak",
"cube steak",
"chicken",
"fish",
"whiting",
"cod",
"shrimp",
"clams",
"calamari",
"veal",
"soy beans",
"liver",
"lobster",
"crab",
"salmon",
"chorizo",
"meat balls",
"corned beef",
"Spam",
"tuna",
"mahi",
"pork",
"ham",
"grouper",
"turkey",
"duck",
"scallops",
"prime rib",
"pastrami"]

exotic_proteins = [
"buzzard",
"caviar",
"mountain oysters",
"stockfish",
"swan",
"quail",
"grouse",
"pheasant",
"venison",
"carp",
"herring",
"tofu",
"synthetic crab",
"squid",
"gizzard",
"escargot"
]

protein_division = ["chopped",
"ground",
"pulled",
"smashed",
"balled",
"pulverized",
"whole",
"sliced",
"chipped",
"scored",
"spatchcocked",
"tenderized",
"clobbered",
"broken",
"diced",
"cubed",
"skewered",
"crushed",
"walloped",
"macerated",
"mushed"]

vegetables = ["sun-dried tomatoes",
"spinach",
"asparagus",
"lentils",
"green beans",
"peas",
"broccoli",
"tossed salad",
"Caesar salad",
"cob salad",
"chef salad",
"house salad",
"Southwest salad",
"Greek salad",
"green tomatoes",
"kale salad",
"okra",
"brussel sprouts",
"zucchini",
"squash",
"snap beans",
"celery",
"fajita veggies",
"cucumbers"]

exotic_vegetables = [
"chayote",
"bamboo sprouts",
"arugala"
]

carbohydrates = ["rolls",
"corn",
"banana bread",
"bread",
"rice",
"potatoes",
"baked beans",
"fava beans",
"white beans",
"red beans",
"black beans",
"quinoa",
"pasta",
"spaghetti",
"bowtie pasta",
"rigatoni",
"baked potatoes",
"smashed potatoes",
"boiled potatoes",
"crackers",
"bread and butter",
"toast",
"Texas toast",
"corn muffins",
"corn bread",
]

exotic_carbohydrates = [
"potato salad",
"pasta salad",
"pupusa",
"crepes",
"hard tack"
]

flavoring_methods = ["salted",
"seasoned",
"braised",
"battered",
"marinated",
"aioli",
"peppered",
"injected",
"brined",
"infused",
"a la mode",
"curry",
"peanut butter",
"bacon-wrapped",
"rendered",
"masala",
"szechuan",
"General Tso's",
"dipped",
"marsala",
"salted and peppered",
"stuffed",
"alfredo",
"al pastor",
"pickle-brined"]

form_factors = ["pies",
"quesadillas",
"ravioli",
"patties",
"fritters",
"-stuffed peppers",
"spears",
"nuggets",
"balls",
"sausage",
"fondue",
", leaf-wrapped,",
", lettuce-wrapped,",
"in corn tortillas",
"in flour tortillas",
"stew",
"soup",
"casserole",
"parmesan",
"loaf"]
'''

# * * * * * * * * * Functions * * * * * * * * * * 
def get_components():
    global heating_methods, exotic_heating_methods, proteins, exotic_proteins, protein_division, vegetables, exotic_vegetables, carbohydrates, exotic_carbohydrates, flavoring_methods, form_factors, data_dict

    with open("dinner_generator_data.json") as json_file:
        data_dict = json.load(json_file)

    heating_methods = data_dict["heating_methods"]
    exotic_heating_methods = data_dict["exotic_heating_methods"]
    proteins = data_dict["proteins"]
    exotic_proteins = data_dict["exotic_proteins"]
    protein_division = data_dict["protein_division"]
    vegetables = data_dict["vegetables"]
    exotic_vegetables = data_dict["exotic_vegetables"]
    carbohydrates = data_dict["carbohydrates"]
    exotic_carbohydrates = data_dict["exotic_carbohydrates"]
    flavoring_methods = data_dict["flavoring_methods"]
    form_factors = data_dict["form_factors"]

    # Open list of components with their origins
    ''' TODO: Read list of origins into another dictionary so that we can match or mix. Need to add option to add these when adding a component. Might be best to put this in the main json file. Need new DEI mode the requires each component to be from a different region, nationalist mode where you specify the region for all the foods, discovery_mode to do random combinations, and default where one random region is selected per idea and then used consistently within that idea only 
    with open("dinner_generator_component_origins.json") as origin_file:
        data_dict = json.load(origin_file)
    '''
    

def get_args():
    global dups_to_avoid, ingredients_to_use, choices, no_ingredient, meal_num, cold_veggie, exotic, add_component, display_best_ideas, discovery_mode
    
    parser = argparse.ArgumentParser(description="Generate meal plans")
    parser.add_argument("--avoid_dup", type=str, default="", nargs="?", help="List any components you wish to avoid duplicating across meals: heating_methods, proteins, protein_division, vegetables, carbohydrates, flavoring_methods. Use a comma and no spaces between components")
    parser.add_argument("--ingredients", type=str, default="", nargs="?", help="List any ingredients you want to use (will be in every meal plan). Use a comma and no spaces between ingredients")
    parser.add_argument("--no_ingredient", type=str, nargs="?", default="", help="Avoid using the specified ingredients in any meal plans (without permanently removing it from the list)")
    parser.add_argument("--meal_num", type=int, default=3, nargs="?", help="Specify the number of meal plans to generate. Default is 3")
    parser.add_argument("--cold_veggie", type=str, nargs="?", default=False, help="Serve the vegetable cold/raw instead of cooking it. Default is False")
    parser.add_argument("--choices", nargs="?", default=False, help="Print the heating methods, flavoring methods, cutting methods, and ingredients available")
    parser.add_argument("--exotic", nargs="?", default=False, help="Include exotic components")
    parser.add_argument("--add_component", nargs="?", default=False, help="Add a component")
    parser.add_argument("--display_best_ideas", nargs="?", default=False, help="Display the 100 best ideas ever")
    parser.add_argument("--discovery_mode", type=str, nargs="?", default=False, help="Display completely random ideas instead of highly-rated ideas")

    args = parser.parse_args()
    dups_to_avoid = args.avoid_dup
    ingredients_to_use = args.ingredients
    no_ingredient = args.no_ingredient
    meal_num = args.meal_num
    display_best_ideas = args.display_best_ideas

    if args.cold_veggie != False:
        cold_veggie = True        

    if args.discovery_mode != False:
        discovery_mode = True

    if args.choices != False:
        choices = True

    if args.exotic != False:
        exotic = True

    if args.add_component != False:
        add_component = True

    if args.display_best_ideas != False:
        display_best_ideas = True


def print_meal_plans():
    #global best_idea
    meal_list = []
    meal_dict = {}

    global heating_methods, proteins, protein_division, vegetables, carbohydrates, flavoring_methods
    i = 1
    protein_specified = False
    vegetable_specified = False
    carbohydrate_specified = False
    protein_avoided = []
    carbohydrate_avoided = []
    vegetable_avoided = []
    cold_salads = []

    print("\n" + "-"*44 + "\nDefinitely NOT Randomly Generated Meal Plans\n" + "-"*44)

    # Ingredient constraints
    # Remove salads from vegetables unless cold_veggie is specified
    for veggie in vegetables:
        if cold_veggie == False:
            if "salad" in veggie:
                cold_salads.append(veggie)

    # Avoid/specify particular ingredients
    for protein in proteins:
        if protein in ingredients_to_use:
            random_protein = protein
            protein_specified = True
        elif protein in no_ingredient:
            protein_avoided.append(protein)

    for veggie in vegetables:
        if veggie in ingredients_to_use:
            random_vegetable = veggie
            vegetable_specified = True
        elif veggie in no_ingredient:
            vegetable_avoided.append(veggie)

    for carb in carbohydrates:
        if carb in ingredients_to_use:
            random_carbohydrate = carb
            carbohydrate_specified = True
        elif carb in no_ingredient:
            carbohydrate_avoided.append(carb)

    for protein in protein_avoided:
        proteins.remove(protein)

    for carb in carbohydrate_avoided:
        carbohydrates.remove(carb)

    for veggie in vegetable_avoided:
        vegetables.remove(veggie)

    for veggie in cold_salads:
        try:
            vegetables.remove(veggie)
        except:
            pass


    # Print specified number of meal plans, or 3 by default
    #while i < meal_num + 1:

    # Create 3x the meals, print the best ones
    #while i < meal_num*100 + 1:
    while i < 101:
        # Choose random values
        form_factor_quotient = random.randrange(0,2)
        random_form_factor = ""

        random_protein_division = random.choice(protein_division)
        if exotic:
            random_heating_method = random.choice(heating_methods + exotic_heating_methods)
            random_veggie_heating_method = random.choice(heating_methods + exotic_heating_methods)
        else:
            random_heating_method = random.choice(heating_methods)
            random_veggie_heating_method = random.choice(heating_methods)

        random_flavoring_method = random.choice(flavoring_methods)

        # Don't put everything into a pie or whatever
        if form_factor_quotient == 1:
            random_form_factor = random.choice(form_factors)

        if protein_specified == False:
            #print("protein not specified, choosing randomly...")
            if exotic:
                random_protein = random.choice(proteins + exotic_proteins)
            else:
                random_protein = random.choice(proteins)

        if vegetable_specified == False:
            #print("veggie not specified, choosing randomly...")
            if exotic:
                random_vegetable = random.choice(vegetables + exotic_vegetables)
            else:
                random_vegetable = random.choice(vegetables)

        if carbohydrate_specified == False:
            #print("carb not specified, choosing randomly...")
            if exotic:
                random_carbohydrate = random.choice(carbohydrates + exotic_carbohydrates)
            else:
                random_carbohydrate = random.choice(carbohydrates)

        # Avoid duplicates
        if "all" in dups_to_avoid:
            heating_methods.remove(random_heating_method)
            proteins.remove(random_protein)
            protein_division.remove(random_protein_division)
            vegetables.remove(random_vegetable)
            carbohydrates.remove(random_carbohydrate)
            flavoring_methods.remove(random_flavoring_method)

        elif "heating_methods" in dups_to_avoid:
            heating_methods.remove(random_heating_method)

        elif "proteins" in dups_to_avoid:
            proteins.remove(random_protein)

        elif "protein_division" in dups_to_avoid:
            protein_division.remove(random_protein_division)

        elif "vegetables" in dups_to_avoid:
            vegetables.remove(random_vegetable)

        elif "carbohydrates" in dups_to_avoid:
            carbohydrates.remove(random_carbohydrate)

        elif "flavoring_methods" in dups_to_avoid:
            flavoring_methods.remove(random_flavoring_method)


        if i == 1:
            if exotic:
                print("Including exotic carbohydrates, proteins, vegetables, and heating methods")
        
            if protein_specified:
                print('Using "' + random_protein + '" as the protein for each meal')

            if carbohydrate_specified:
                print('Using "' + random_carbohydrate + '" as the carbohydrate for each meal')

            if vegetable_specified:
                print('Using "' + random_vegetable + '" as the vegetable for each meal')

            # If any ingredients have been avoided...
            if len(protein_avoided) + len(vegetable_avoided) + len(carbohydrate_avoided) > 0:

                if len(protein_avoided) > 0:
                    print("\nAvoiding these proteins:")
                    avoided_protein_string = ""
                    for protein in protein_avoided:
                        avoided_protein_string = avoided_protein_string + protein + ", "

                    print(avoided_protein_string[0:-2])

                if len(vegetable_avoided) > 0:
                    print("\nAvoiding these vegetables:")
                    avoided_veggie_string = ""
                    for veggie in vegetable_avoided:
                        avoided_veggie_string = avoided_veggie_string + veggie + ", "

                    print(avoided_veggie_string[0:-2])

                if len(carbohydrate_avoided) > 0:
                    print("\nAvoiding these carbohydrates:")
                    avoided_carb_string = ""
                    for carb in carbohydrate_avoided:
                        avoided_carb_string = avoided_carb_string + carb + ", "

                    print(avoided_carb_string[0:-2])

            if cold_veggie:
                print("\nRecommending cold/raw vegetables\n")
            else:
                print("\nVegetables are cooked by default, so not including cold vegetable salads\n")

        random_protein_plus_space = random_protein + " "

        component_list = []     # List of components used in the meal idea

        # If the vegetable is a salad
        if cold_veggie == True:
            # Print out a meal plan in this format [heating_method], [flavoring_method] [protein_division] [protein] with [vegetable] and [carbohydrate]
            # Example: Baked, seasoned ground beef with rice and asparagus
            if random_form_factor == "":
                meal_idea = random_protein_division.capitalize() + " " + random_flavoring_method + " " + random_protein + ", " + random_heating_method + ", with " + random_vegetable + " and " + random_carbohydrate
                component_list = [random_protein_division, random_flavoring_method, random_protein, random_heating_method, random_vegetable, + random_carbohydrate]
            else:
                meal_idea = random_flavoring_method.capitalize() + " " + random_protein_plus_space.replace("s "," ") + random_form_factor + " with " + random_vegetable + " and " + random_carbohydrate
                meal_idea = meal_idea.replace(" ,", ",")
                meal_idea = meal_idea.replace(" -", "-")
                component_list = [random_flavoring_method, random_protein_plus_space, + random_form_factor, random_vegetable, random_carbohydrate]

        else:
            # Print out a meal plan in this format [heating_method], [flavoring_method] [protein_division] [protein] with [vegetable cooking method] [vegetable] and [carbohydrate]
            # Example: Baked, seasoned ground beef with rice and asparagus
            if random_form_factor == "":
                meal_idea = random_protein_division.capitalize() + " " + random_flavoring_method + " " + random_protein + ", " + random_heating_method + ", with " + random_veggie_heating_method + " " + random_vegetable + " and " + random_carbohydrate
                component_list = [random_protein_division, random_flavoring_method, random_protein, random_heating_method, random_veggie_heating_method, random_vegetable, random_carbohydrate]
            else:
                meal_idea = random_flavoring_method.capitalize() + " " + random_protein_plus_space.replace("s "," ") + random_form_factor + " with " + random_veggie_heating_method + " " + random_vegetable + " and " + random_carbohydrate
                component_list = [random_flavoring_method, random_protein_plus_space, random_form_factor, random_veggie_heating_method, random_vegetable, random_carbohydrate]
                meal_idea = meal_idea.replace(" ,", ",")
                meal_idea = meal_idea.replace(" -", "-")


        #meal_list.append(meal_idea)
        meal_dict[meal_idea] = component_list
        meal_list = list(meal_dict)

        i = i + 1

    i = 1
    meal_scores_dict = {}
    #for meal_idea in meal_list:
    for meal_idea,component_list in meal_dict.items():

        relevance_score = 0

        # Go through the component_list for each meal_idea
        for component in component_list:
            other_components = [x for x in component_list if x != component]
            for other_component in other_components:
                try:
                    #print(component + "+" + other_component + ": " + str(data_dict[component +"+" + other_component]))

                    # Add up the relevance scores of each component pairing
                    relevance_score = relevance_score + data_dict[component +"+" + other_component]
                    '''
                    if data_dict[component +"+" + other_component] != 0:
                        print(component + "+" + other_component + ": " + str(data_dict[component +"+" + other_component]))
                        #pass
                    '''
                except:
                    pass

        # Change the value from component_list to the combined relevance scores
        meal_scores_dict[meal_idea] = relevance_score

    # If discovery_mode is not enabled, sort the meal_dict by relevance_score before printing
    if discovery_mode == False:
        # Sort the meal_dict by value (combined relevance score)
        meal_scores_dict = dict(sorted(meal_scores_dict.items(), key=lambda item: item[1], reverse=True))

    choices_dict = {}

    # Loop through the top meal_num ideas
    i = 1
    for meal_idea,relevance_score in meal_scores_dict.items():
        print(str(i) + ". " + meal_idea + " (" + str(relevance_score) +")")
        #print(component_list)
        choices_dict[i] = meal_idea
        i = i + 1
        if i > meal_num:
            #print(meal_list)
            break
    #print(choices_dict)

    #meal_to_copy = ""
    best_idea = ""
    #meal_to_copy_str = ""
    
    #while meal_to_copy != "q" and meal_to_copy != "r":
    while best_idea != "q" and best_idea != "r":
        best_idea = input("\nEnter the number of the best meal idea or 'q' to quit or 'r' to retry> ")
        #meal_to_copy = input("\nEnter the number of the best meal idea or 'q' to quit or 'r' to retry> ")
        #meal_to_copy_list = meal_to_copy.split(",")
        #print(meal_to_copy_list)

        #for meal_index in meal_to_copy_list:
        try:
            best_idea = int(best_idea)
        except:
            pass

        if isinstance(best_idea,int):
            #meal_to_copy_str = meal_to_copy_str + meal_list[int(meal_index)-1] + "\n"
            #meal_to_copy_str = pyperclip.paste() + meal_list[int(meal_index)-1] + "\n"
            #pyperclip.copy(meal_to_copy_str)
            #print(meal_to_copy_str)

            # If the user rates one of the ideas "best"
            best_idea = int(best_idea)


            #if best_idea > len(meal_dict) or best_idea < 1:
            if best_idea > len(meal_list) or best_idea < 1:
                print("Invalid choice '" + str(best_idea) + "'")
                #print("Please enter a number between 1 and " + str(meal_num)))
                print("Please enter a number between 1 and " + str(meal_num))
                continue

            # Record meal ratings in the accompanying JSON file
            #record_ratings(meal_list[best_idea-1])
            #print(meal_dict[str(best_idea-1)])
            #record_ratings(meal_list[str(best_idea-1)])
            #record_ratings(meal_list[best_idea-1], meal_dict[meal_list[best_idea-1]])
            
            #print(best_idea)
            #print(choices_dict[best_idea])
            #print(meal_dict[choices_dict[best_idea]])
            record_ratings(choices_dict[best_idea], meal_dict[choices_dict[best_idea]], meal_scores_dict[choices_dict[best_idea]])

            # Generate more meal ideas
            print_meal_plans()

        else:
            if best_idea == "q":
                exit()
            elif best_idea == "r":
                print_meal_plans()
            else:
                print("Invalid choice '" + str(best_idea) + "'")

    #pyperclip.copy(meal_to_copy_str)

def print_choices():
    i = 1
    print("+" + "-"*17 + "+\n| Heating Methods |\n+" + "-"*17 + "+")
    for method in heating_methods:
        print(str(i) + ". " + method.capitalize())
        i = i + 1

    i = 1
    print("\n+" + "-"*18 + "+\n| Protein Division |\n+" + "-"*18 + "+")
    for method in protein_division:
        print(str(i) + ". " + method.capitalize())
        i = i + 1

    i = 1
    print("\n+" + "-"*19 + "+\n| Flavoring Methods |\n+" + "-"*19 + "+")
    for method in flavoring_methods:
        print(str(i) + ". " + method.capitalize())
        i = i + 1

    i = 1
    print("\n+" + "-"*10 + "+\n| Proteins |\n+" + "-"*10 + "+")
    for protein in proteins:
        print(str(i) + ". " + protein.capitalize())
        i = i + 1

    i = 1
    print("\n+" + "-"*12 + "+\n| Vegetables |\n+" + "-"*12 + "+")
    for veggie in vegetables:
        print(str(i) + ". " + veggie.capitalize())
        i = i + 1

    i = 1
    print("\n+" + "-"*15 + "+\n| Carbohydrates |\n+" + "-"*15 + "+")
    for carb in carbohydrates:
        print(str(i) + ". " + carb.capitalize())
        i = i + 1

    i = 1
    print("\n+" + "-"*22 + "+\n| Exotic Carbohydrates |\n+" + "-"*22 + "+")
    for carb in exotic_carbohydrates:
        print(str(i) + ". " + carb.capitalize())
        i = i + 1

    i = 1
    print("\n+" + "-"*17 + "+\n| Exotic Proteins |\n+" + "-"*17 + "+")
    for protein in exotic_proteins:
        print(str(i) + ". " + protein.capitalize())
        i = i + 1

    i = 1
    print("\n+" + "-"*19 + "+\n| Exotic Vegetables |\n+" + "-"*19 + "+")
    for veggie in exotic_vegetables:
        print(str(i) + ". " + veggie.capitalize())
        i = i + 1

    i = 1
    print("\n+" + "-"*24 + "+\n| Exotic Heating Methods |\n+" + "-"*24 + "+")
    for heat_method in exotic_heating_methods:
        print(str(i) + ". " + heat_method.capitalize())
        i = i + 1

''' Commented out on 01/13/2024
def dedup_clip():
    deduped_clipboard_str = ""
    clipboard_list = pyperclip.paste().split("\n")
    clipboard_set = set(clipboard_list)
    
    for meal in clipboard_set:
        deduped_clipboard_str = deduped_clipboard_str + meal + "\n"

    pyperclip.copy(deduped_clipboard_str)
'''

def get_recipe():
    # TODO
    # Get a recipe for a particular dinner idea from Bard
    url = "https://bard.google.com/v1alpha1/query"
    headers = {"Authorization": "Bearer YOUR_API_KEY"}
    data = {"query": query}

    response = requests.post(url, headers=headers, data=data)
    if response.status_code == 200:
        data = response.json()
        return data["result"]
    else:
        raise Exception(f"Error querying Google Bard: {response.status_code}")


def record_ratings(best_idea,component_list, relevance_score):
    global data_dict

    # TODO
    # Create better ideas by training the script on which types of components go well together
    print("What makes \"" + best_idea + "\" the best idea? (Enter the number of each that goes together, separated by a comma)")

    #for component in component_list:
     #   print(component)

    # Get all combinations of 2 values
    combinations = list(itertools.combinations(component_list, 2))

    with open("dinner_generator_data.json","r") as json_file:
        dinner_generator_data = json.load(json_file)

    short_combo_list = []

    i = 1
    # Print all combinations
    for combination in combinations:
        if combination[0][-1] == "s":
            try:
                # Only compare components that make sense
                if combination[0].strip() in proteins and combination[1].strip() in heating_methods \
                or combination[0].strip() in proteins and combination[1].strip() in exotic_heating_methods \
                or combination[0].strip() in proteins and combination[1].strip() in flavoring_methods \
                or combination[0].strip() in proteins and combination[1].strip() in vegetables \
                or combination[0].strip() in proteins and combination[1].strip() in exotic_vegetables \
                or combination[0].strip() in proteins and combination[1].strip() in carbohydrates \
                or combination[0].strip() in proteins and combination[1].strip() in exotic_carbohydrates \
                or combination[0].strip() in proteins and combination[1].strip() in protein_division \
                or combination[0].strip() in proteins and combination[1].strip() in flavoring_methods \
                or combination[0].strip() in proteins and combination[1].strip() in form_factors \
                or combination[0].strip() in vegetables and combination[1].strip() in carbohydrates \
                or combination[0].strip() in vegetables and combination[1].strip() in exotic_carbohydrates \
                or combination[0].strip() in vegetables and combination[1].strip() in heating_methods \
                or combination[0].strip() in vegetables and combination[1].strip() in exotic_heating_methods \
                or combination[0].strip() in vegetables and combination[1].strip() in proteins \
                or combination[0].strip() in vegetables and combination[1].strip() in exotic_proteins \
                or combination[0].strip() in carbohydrates and combination[1].strip() in proteins \
                or combination[0].strip() in carbohydrates and combination[1].strip() in exotic_proteins \
                or combination[0].strip() in carbohydrates and combination[1].strip() in vegetables \
                or combination[0].strip() in carbohydrates and combination[1].strip() in exotic_vegetables \
                or combination[1].strip() in proteins and combination[0].strip() in heating_methods \
                or combination[1].strip() in proteins and combination[0].strip() in exotic_heating_methods \
                or combination[1].strip() in proteins and combination[0].strip() in flavoring_methods \
                or combination[1].strip() in proteins and combination[0].strip() in vegetables \
                or combination[1].strip() in proteins and combination[0].strip() in exotic_vegetables \
                or combination[1].strip() in proteins and combination[0].strip() in carbohydrates \
                or combination[1].strip() in proteins and combination[0].strip() in exotic_carbohydrates \
                or combination[1].strip() in proteins and combination[0].strip() in protein_division \
                or combination[1].strip() in proteins and combination[0].strip() in flavoring_methods \
                or combination[1].strip() in proteins and combination[0].strip() in form_factors \
                or combination[1].strip() in vegetables and combination[0].strip() in carbohydrates \
                or combination[1].strip() in vegetables and combination[0].strip() in exotic_carbohydrates \
                or combination[1].strip() in vegetables and combination[0].strip() in heating_methods \
                or combination[1].strip() in vegetables and combination[0].strip() in exotic_heating_methods \
                or combination[1].strip() in vegetables and combination[0].strip() in proteins \
                or combination[1].strip() in vegetables and combination[0].strip() in exotic_proteins \
                or combination[1].strip() in carbohydrates and combination[0].strip() in proteins \
                or combination[1].strip() in carbohydrates and combination[0].strip() in exotic_proteins \
                or combination[1].strip() in carbohydrates and combination[0].strip() in vegetables \
                or combination[1].strip() in carbohydrates and combination[0].strip() in exotic_vegetables:
                    print(str(i) + ". \"" + combination[0].capitalize().strip() + "\" don't not go with \"" + combination[1].strip() + "\" (" + str(dinner_generator_data[combination[0].strip() + "+" + combination[1].strip()]) + ")")
                    short_combo_list.append([combination[0], combination[1]])
                    i = i + 1
            except:
                try:
                    # Only compare components that make sense
                    if combination[0].strip() in proteins and combination[1].strip() in heating_methods \
                    or combination[0].strip() in proteins and combination[1].strip() in exotic_heating_methods \
                    or combination[0].strip() in proteins and combination[1].strip() in flavoring_methods \
                    or combination[0].strip() in proteins and combination[1].strip() in vegetables \
                    or combination[0].strip() in proteins and combination[1].strip() in exotic_vegetables \
                    or combination[0].strip() in proteins and combination[1].strip() in carbohydrates \
                    or combination[0].strip() in proteins and combination[1].strip() in exotic_carbohydrates \
                    or combination[0].strip() in proteins and combination[1].strip() in protein_division \
                    or combination[0].strip() in proteins and combination[1].strip() in flavoring_methods \
                    or combination[0].strip() in proteins and combination[1].strip() in form_factors \
                    or combination[0].strip() in vegetables and combination[1].strip() in carbohydrates \
                    or combination[0].strip() in vegetables and combination[1].strip() in exotic_carbohydrates \
                    or combination[0].strip() in vegetables and combination[1].strip() in heating_methods \
                    or combination[0].strip() in vegetables and combination[1].strip() in exotic_heating_methods \
                    or combination[0].strip() in vegetables and combination[1].strip() in proteins \
                    or combination[0].strip() in vegetables and combination[1].strip() in exotic_proteins \
                    or combination[0].strip() in carbohydrates and combination[1].strip() in proteins \
                    or combination[0].strip() in carbohydrates and combination[1].strip() in exotic_proteins \
                    or combination[0].strip() in carbohydrates and combination[1].strip() in vegetables \
                    or combination[0].strip() in carbohydrates and combination[1].strip() in exotic_vegetables \
                    or combination[1].strip() in proteins and combination[0].strip() in heating_methods \
                    or combination[1].strip() in proteins and combination[0].strip() in exotic_heating_methods \
                    or combination[1].strip() in proteins and combination[0].strip() in flavoring_methods \
                    or combination[1].strip() in proteins and combination[0].strip() in vegetables \
                    or combination[1].strip() in proteins and combination[0].strip() in exotic_vegetables \
                    or combination[1].strip() in proteins and combination[0].strip() in carbohydrates \
                    or combination[1].strip() in proteins and combination[0].strip() in exotic_carbohydrates \
                    or combination[1].strip() in proteins and combination[0].strip() in protein_division \
                    or combination[1].strip() in proteins and combination[0].strip() in flavoring_methods \
                    or combination[1].strip() in proteins and combination[0].strip() in form_factors \
                    or combination[1].strip() in vegetables and combination[0].strip() in carbohydrates \
                    or combination[1].strip() in vegetables and combination[0].strip() in exotic_carbohydrates \
                    or combination[1].strip() in vegetables and combination[0].strip() in heating_methods \
                    or combination[1].strip() in vegetables and combination[0].strip() in exotic_heating_methods \
                    or combination[1].strip() in vegetables and combination[0].strip() in proteins \
                    or combination[1].strip() in vegetables and combination[0].strip() in exotic_proteins \
                    or combination[1].strip() in carbohydrates and combination[0].strip() in proteins \
                    or combination[1].strip() in carbohydrates and combination[0].strip() in exotic_proteins \
                    or combination[1].strip() in carbohydrates and combination[0].strip() in vegetables \
                    or combination[1].strip() in carbohydrates and combination[0].strip() in exotic_vegetables:
                        print(str(i) + ". \"" + combination[0].capitalize().strip() + "\" don't not go with \"" + combination[1].strip() + "\" (" + str(dinner_generator_data[combination[1].strip() + "+" + combination[0].strip()]) + ")")
                        short_combo_list.append([combination[0], combination[1]])
                        i = i + 1
                except:
                    #print("Could not find \"" + combination[1] + "+" + combination[0] + "\" or \"" + combination[0] + "+" + combination[1] + "\"")
                    pass
        else:
            try:
                # Only compare components that make sense
                if combination[0].strip() in proteins and combination[1].strip() in heating_methods \
                or combination[0].strip() in proteins and combination[1].strip() in exotic_heating_methods \
                or combination[0].strip() in proteins and combination[1].strip() in flavoring_methods \
                or combination[0].strip() in proteins and combination[1].strip() in vegetables \
                or combination[0].strip() in proteins and combination[1].strip() in exotic_vegetables \
                or combination[0].strip() in proteins and combination[1].strip() in carbohydrates \
                or combination[0].strip() in proteins and combination[1].strip() in exotic_carbohydrates \
                or combination[0].strip() in proteins and combination[1].strip() in protein_division \
                or combination[0].strip() in proteins and combination[1].strip() in flavoring_methods \
                or combination[0].strip() in proteins and combination[1].strip() in form_factors \
                or combination[0].strip() in vegetables and combination[1].strip() in carbohydrates \
                or combination[0].strip() in vegetables and combination[1].strip() in exotic_carbohydrates \
                or combination[0].strip() in vegetables and combination[1].strip() in heating_methods \
                or combination[0].strip() in vegetables and combination[1].strip() in exotic_heating_methods \
                or combination[0].strip() in vegetables and combination[1].strip() in proteins \
                or combination[0].strip() in vegetables and combination[1].strip() in exotic_proteins \
                or combination[0].strip() in carbohydrates and combination[1].strip() in proteins \
                or combination[0].strip() in carbohydrates and combination[1].strip() in exotic_proteins \
                or combination[0].strip() in carbohydrates and combination[1].strip() in vegetables \
                or combination[0].strip() in carbohydrates and combination[1].strip() in exotic_vegetables \
                or combination[1].strip() in proteins and combination[0].strip() in heating_methods \
                or combination[1].strip() in proteins and combination[0].strip() in exotic_heating_methods \
                or combination[1].strip() in proteins and combination[0].strip() in flavoring_methods \
                or combination[1].strip() in proteins and combination[0].strip() in vegetables \
                or combination[1].strip() in proteins and combination[0].strip() in exotic_vegetables \
                or combination[1].strip() in proteins and combination[0].strip() in carbohydrates \
                or combination[1].strip() in proteins and combination[0].strip() in exotic_carbohydrates \
                or combination[1].strip() in proteins and combination[0].strip() in protein_division \
                or combination[1].strip() in proteins and combination[0].strip() in flavoring_methods \
                or combination[1].strip() in proteins and combination[0].strip() in form_factors \
                or combination[1].strip() in vegetables and combination[0].strip() in carbohydrates \
                or combination[1].strip() in vegetables and combination[0].strip() in exotic_carbohydrates \
                or combination[1].strip() in vegetables and combination[0].strip() in heating_methods \
                or combination[1].strip() in vegetables and combination[0].strip() in exotic_heating_methods \
                or combination[1].strip() in vegetables and combination[0].strip() in proteins \
                or combination[1].strip() in vegetables and combination[0].strip() in exotic_proteins \
                or combination[1].strip() in carbohydrates and combination[0].strip() in proteins \
                or combination[1].strip() in carbohydrates and combination[0].strip() in exotic_proteins \
                or combination[1].strip() in carbohydrates and combination[0].strip() in vegetables \
                or combination[1].strip() in carbohydrates and combination[0].strip() in exotic_vegetables:
                    print(str(i) + ". \"" + combination[0].capitalize().strip() + "\" doesn't not go with \"" + combination[1].strip() + "\" (" + str(dinner_generator_data[combination[0].strip() + "+" + combination[1].strip()]) + ")")
                    short_combo_list.append([combination[0], combination[1]])
                    i = i + 1
            except:
                try:
                    # Only compare components that make sense
                    if combination[0].strip() in proteins and combination[1].strip() in heating_methods \
                    or combination[0].strip() in proteins and combination[1].strip() in exotic_heating_methods \
                    or combination[0].strip() in proteins and combination[1].strip() in flavoring_methods \
                    or combination[0].strip() in proteins and combination[1].strip() in vegetables \
                    or combination[0].strip() in proteins and combination[1].strip() in exotic_vegetables \
                    or combination[0].strip() in proteins and combination[1].strip() in carbohydrates \
                    or combination[0].strip() in proteins and combination[1].strip() in exotic_carbohydrates \
                    or combination[0].strip() in proteins and combination[1].strip() in protein_division \
                    or combination[0].strip() in proteins and combination[1].strip() in flavoring_methods \
                    or combination[0].strip() in proteins and combination[1].strip() in form_factors \
                    or combination[0].strip() in vegetables and combination[1].strip() in carbohydrates \
                    or combination[0].strip() in vegetables and combination[1].strip() in exotic_carbohydrates \
                    or combination[0].strip() in vegetables and combination[1].strip() in heating_methods \
                    or combination[0].strip() in vegetables and combination[1].strip() in exotic_heating_methods \
                    or combination[0].strip() in vegetables and combination[1].strip() in proteins \
                    or combination[0].strip() in vegetables and combination[1].strip() in exotic_proteins \
                    or combination[0].strip() in carbohydrates and combination[1].strip() in proteins \
                    or combination[0].strip() in carbohydrates and combination[1].strip() in exotic_proteins \
                    or combination[0].strip() in carbohydrates and combination[1].strip() in vegetables \
                    or combination[0].strip() in carbohydrates and combination[1].strip() in exotic_vegetables \
                    or combination[1].strip() in proteins and combination[0].strip() in heating_methods \
                    or combination[1].strip() in proteins and combination[0].strip() in exotic_heating_methods \
                    or combination[1].strip() in proteins and combination[0].strip() in flavoring_methods \
                    or combination[1].strip() in proteins and combination[0].strip() in vegetables \
                    or combination[1].strip() in proteins and combination[0].strip() in exotic_vegetables \
                    or combination[1].strip() in proteins and combination[0].strip() in carbohydrates \
                    or combination[1].strip() in proteins and combination[0].strip() in exotic_carbohydrates \
                    or combination[1].strip() in proteins and combination[0].strip() in protein_division \
                    or combination[1].strip() in proteins and combination[0].strip() in flavoring_methods \
                    or combination[1].strip() in proteins and combination[0].strip() in form_factors \
                    or combination[1].strip() in vegetables and combination[0].strip() in carbohydrates \
                    or combination[1].strip() in vegetables and combination[0].strip() in exotic_carbohydrates \
                    or combination[1].strip() in vegetables and combination[0].strip() in heating_methods \
                    or combination[1].strip() in vegetables and combination[0].strip() in exotic_heating_methods \
                    or combination[1].strip() in vegetables and combination[0].strip() in proteins \
                    or combination[1].strip() in vegetables and combination[0].strip() in exotic_proteins \
                    or combination[1].strip() in carbohydrates and combination[0].strip() in proteins \
                    or combination[1].strip() in carbohydrates and combination[0].strip() in exotic_proteins \
                    or combination[1].strip() in carbohydrates and combination[0].strip() in vegetables \
                    or combination[1].strip() in carbohydrates and combination[0].strip() in exotic_vegetables:
                        print(str(i) + ". \"" + combination[0].capitalize().strip() + "\" doesn't not go with \"" + combination[1].strip() + "\" (" + str(dinner_generator_data[combination[1].strip() + "+" + combination[0].strip()]) + ")")
                        short_combo_list.append([combination[0], combination[1]])
                        i = i + 1
                except:
                    #print("Could not find \"" + combination[1] + "+" + combination[0] + "\" or \"" + combination[0] + "+" + combination[1] + "\"")
                    pass
        #i = i + 1

    good_combination_str = input("> ")

    valid_list_pattern = re.compile("[\d]+[\, \d]*")

    while True:
        if valid_list_pattern.match(good_combination_str):
            good_combination_list = good_combination_str.split(",")
            break
        else:
            print("Invalid format, please try again")
            good_combination_str = input(">")

    # Commented out on 01/13/2024
    '''
    with open("dinner_generator_data.json") as json_file:
        combination_dict = json.load(json_file)
    #print(combination_dict)

    # Search for the combination in the combination_dict and increase the relevance score
    for combination_num in good_combination_list:
        #print(combinations[int(combination_num)-1])
        combo_order_1 = combinations[int(combination_num)-1][0].strip() + "+" + combinations[int(combination_num)-1][1].strip()
        combo_order_2 = combinations[int(combination_num)-1][1].strip() + "+" + combinations[int(combination_num)-1][0].strip()

        if combo_order_1 in combination_dict:
            print("Adding 100 to the value for the key \"" + combo_order_1 + "\" in dinner_generator_data.json")
            combination_dict[combo_order_1] = combination_dict[combo_order_1]+100
        elif combo_order_2 in combination_dict:
            print("Adding 100 to the value for the key \"" + combo_order_2 + "\" in dinner_generator_data.json")
            combination_dict[combo_order_2] = combination_dict[combo_order_2]+100
        else:
            print("Error: \"" + combo_order_1 + "\" not found in dinner_generator_data.json")
            print("Error: \"" + combo_order_2 + "\" not found in dinner_generator_data.json")

    #with open("dinner_generator_data.json") as json_file:
    #    data_dict = json.load(json_file)
    #print(combination_dict)
    '''

    # Search for the combination in the combination_dict and increase the relevance score
    for combination_num in good_combination_list:
        #print(combinations[int(combination_num)-1])
        #combo_order_1 = combinations[int(combination_num)-1][0].strip() + "+" + combinations[int(combination_num)-1][1].strip()
        #combo_order_2 = combinations[int(combination_num)-1][1].strip() + "+" + combinations[int(combination_num)-1][0].strip()
        
        combo_order_1 = short_combo_list[int(combination_num)-1][0].strip() + "+" + short_combo_list[int(combination_num)-1][1].strip()
        combo_order_2 = short_combo_list[int(combination_num)-1][1].strip() + "+" + short_combo_list[int(combination_num)-1][0].strip()

        if combo_order_1 in data_dict:
            if data_dict[combo_order_1] < 1000:  # Consider 1000 to be the apex of relevance
                #print("Adding 100 to the value for the key \"" + combo_order_1 + "\" in dinner_generator_data.json")
                data_dict[combo_order_1] = data_dict[combo_order_1]+100
            else:
                print("\"" + combo_order_1 + "\" in already achieved the maximum relevance score (1000)!")
        elif combo_order_2 in data_dict:
            if data_dict[combo_order_2] < 1000:  # Consider 1000 to be the apex of relevance
                #print("Adding 100 to the value for the key \"" + combo_order_2 + "\" in dinner_generator_data.json")
                data_dict[combo_order_2] = data_dict[combo_order_2]+100
            else:
                print("\"" + combo_order_2 + "\" in already achieved the maximum relevance score (1000)!")
        else:
            print("Error: \"" + combo_order_1 + "\" not found in dinner_generator_data.json")
            print("Error: \"" + combo_order_2 + "\" not found in dinner_generator_data.json")

    # Record best_idea up to 100. When we go over 100, push out the lowest-scored meal idea
    best_idea_dict = data_dict["best_ideas"]

    if len(best_idea_dict) > 100:
        #print("len(best_idea_dict = " + str(len(best_idea_dict)) + ")")
        # Add the new best_idea to the best_idea_dict. Add in 100 for every good combination
        best_idea_dict[best_idea] = relevance_score + (100*len(good_combination_list))

        # Order the best_idea_dict in descending order of relevance_score
        best_idea_dict = dict(sorted(best_idea_dict.items(), key=lambda item: item[1], reverse=True))

        # Remove the best_idea with the lowest relevance_score
        #print(best_idea_dict.popitem())
        best_idea_dict.popitem()
        #print(best_idea_dict)

    else:
        best_idea_dict[best_idea] = relevance_score + (100*len(good_combination_list))

        # Order the best_idea_dict in descending order of relevance_score
        best_idea_dict = dict(sorted(best_idea_dict.items(), key=lambda item: item[1], reverse=True))
        #print(best_idea_dict)
        #exit()

    # Re-write the best_ideas_dict
    data_dict["best_ideas"] = best_idea_dict

    with open("dinner_generator_data.json","w") as json_file:
        json_file.write(json.dumps(data_dict))


def create_components():
    # TODO
    # Enable users to add a component to any of the component lists and make add all the necessary associations to dinner_generator_data.json
    component_categories = ["heating_methods", "exotic_heating_methods", "proteins", "exotic_proteins", "protein_division", "vegetables", "exotic_vegetables", "carbohydrates", "exotic_carbohydrates", "flavoring_methods", "form_factors"]

    print("Select a category of the new component:")

    i=1
    for category in component_categories:
        print(str(i) + ". " + category.replace("_"," ").capitalize())
        i=i+1

    print(str(i) + ". Exit")

    while True:
        component_category = input("> ")

        component_category = component_category.replace(" ","_").lower()

        if component_category == "Exit" or component_category == str(len(component_categories)+1):
            exit()
        elif component_category not in component_categories:
            #print("component_category: " + component_category + " is not found in component_categories")
            try:
                if int(component_category) <= len(component_categories):
                    #print("component_category: " + component_category + " is an int")
                    component_category = str(component_categories[int(component_category)-1])
                    #print("component_category: " + str(component_category))
                    break
            except:
                print("\"" + component_category + "\" not found. Please try again")
            #print("\"" + component_category + "\" not found. Please try again")
        else:
            break


    print("----------" + "-"*len(component_category))
    print("Category: " + component_category)
    component_name = input("Enter the name of the component\n> ")

    print("----------" + "-"*len(component_category))
    print("Category: " + component_category)
    print("Name: " + component_name)


    with open("dinner_generator_data.json","r") as json_file:
        data_dict = json.load(json_file)

    for category in component_categories:
        if component_name in data_dict[category]:
            print("Component already exists!")
            exit()

    #print(data_dict[component_category])
    #input("<ENTER> to add")
    data_dict[component_category].append(component_name)
    #print(data_dict[component_category])

    component_categories.remove(component_category)
    try:
        component_categories.remove("exotic_" + component_category)
    except:
        pass
    #print(component_categories)
    
    for category in component_categories:
        for component in data_dict[category]:
            data_dict[component + "+" + component_name] = 0
            #print(component + "+" + component_name)

    with open("dinner_generator_data.json","w") as json_file:
        json_file.write(json.dumps(data_dict))




def adjust_discovery():
    # TODO
    # Allow the user to choose more or less plausible ideas. More plausible ideas should have a threshold for relevance, less plausible ideas should be random
    # Also allow user to request only the "best" idea: the one with the highest relevance between all components
    pass


def print_best_ideas():
    with open("dinner_generator_data.json","r") as json_file:
        data_dict = json.load(json_file)

    best_ideas_dict = data_dict["best_ideas"]

    # Order in descending order of relevance_score
    best_ideas_dict = dict(sorted(best_ideas_dict.items(), key=lambda item: item[1], reverse=True))

    i=1
    for idea,score in best_ideas_dict.items():
        print(str(i) + ". " + idea + " (" + str(score) + ")")
        i = i + 1

# * * * * * * * * * Steps * * * * * * * * * * 

# Get the components from dinner_generator_data.json
get_components()

# Get arguments from user
get_args()

# Let the user add components if desired
if add_component == True:
    create_components()
    exit()

if display_best_ideas == True:
    print_best_ideas()
    exit()

# Let user see the component lists if desired
if choices == True:
    print_choices()
    exit()

# Generate meal ideas
print_meal_plans()

# Ask the user which idea is the best
#record_ratings() # Called by print_meal_plans()

# Ask user if they want to elaborate their answer

# Update the revelance scores accordingly

# Give user option to get recipe from Bard, generate more meal ideas, or quit
#get_recipe()