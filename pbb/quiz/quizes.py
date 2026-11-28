quiz_lambdas = {
    "A potato-themed card game has {n} cards, and each card has a {n} in {n} chance of being a rare potato variety. If a player draws {n} cards from the deck, what is the expected number of rare potato varieties drawn?":
    lambda n: 1 / n[2] * n[3],
    "A potato-themed board game has {n} spaces, and each space has a {n} in {n} chance of triggering a special event. If a player moves through all {n} spaces, what is the expected number of special events that will be triggered?":
    lambda n: n[0] / n[2],
    "A potato puzzle has {n} pieces, and each piece has a {n} in {n} chance of being placed in the correct position. What is the expected number of pieces that will be correctly placed after assembling the puzzle?":
    lambda n: n[0] / n[2],
    "A potato-themed board game has {n} spaces, and each space has a {n}% chance of triggering a special event. If a player moves through all {n} spaces, what is the expected number of special events that will be triggered?":
    lambda n: n[0] * (n[1] / 100),
    'A potato-themed board game has {n} spaces. If every {w} space is a "Potato Power-Up" space, how many Potato Power-Up spaces are there in the game?':
    lambda n: n[0] / n[1],
    "Samantha is making potato pancakes. If her recipe makes {n} pancakes, and she wants to make {n} pancakes, how many times does she need to multiply the recipe?":
    lambda n: n[1] / n[0],
    "Jamie is making potato pancakes. He multiplies his recipe by {n}. If his original recipe makes {n} pancakes, how many pancakes does he make with the multiplied recipe?":
    lambda n: n[0] * n[1],
    "A recipe for potato stew calls for {n} kilograms of potatoes, {n}/{n} cup of olive oil, and {n}/{n} cup of herbs. If you want to make {n} servings and each serving is {n} grams of stew, how many cups of herbs should you use?":
    lambda n: (n[6] / (n[0] * 1000)) * n[5] * (n[3] / n[4]),
    "A recipe calls for {n} pounds of potatoes to make potato salad. If you want to make {n}/{n} of the recipe, how many pounds of potatoes will you need?":
    lambda n: n[0] * (n[1] / n[2]),
    "A recipe calls for {n} pounds of potatoes to make potato soup. If you want to make {n}/{n} of the recipe, how many pounds of potatoes will you need?":
    lambda n: n[0] * (n[1] / n[2]),
    "A recipe calls for {n} kilograms of potatoes to make mashed potatoes. If you want to make {n}/{n} of the recipe, how many kilograms of potatoes will you need?":
    lambda n: n[0] * (n[1] / n[2]),
    "A chef is making potato salad for a picnic. Each serving of potato salad requires {n} grams of potatoes. If the chef wants to make {n} servings of potato salad, how many kilograms of potatoes does the chef need?":
    lambda n: (n[0] * n[1]) / 1000,
    "A restaurant serves mashed potatoes. If they need to serve {n} servings and each serving is {n} grams of mashed potatoes, how many kilograms of mashed potatoes do they need?":
    lambda n: (n[0] * n[1]) / 1000,
    "A chef wants to make sweet potato fries for a restaurant. If each serving requires {n} grams of sweet potatoes, and the chef plans to make {n} servings, how many kilograms of sweet potatoes are needed?":
    lambda n: (n[0] * n[1]) / 1000,
    "A chef is making potato soup. If each bowl of soup requires {n}/{n} cup of diced potatoes, and he wants to serve {n} bowls, how many cups of potatoes does he need?":
    lambda n: (n[0] / n[1]) * n[2],
    "A chef is making potato salad. If each potato salad requires {n}/{n} cup of diced potatoes, and he wants to make {n} salads, how many cups of potatoes does he need?":
    lambda n: (n[0] / n[1]) * n[2],
    "A potato recipe calls for {n} pounds of potatoes, {n}/{n} cup of milk, and {n}/{n} cup of butter. If you want to make {n} servings, how many pounds of potatoes will you need?":
    lambda n: n[0] * n[5],
    "A potato recipe that makes {n} servings calls for {n} pounds of potatoes, {n}/{n} cup of milk, and {n}/{n} cup of butter. If you want to make {n} servings, how many pounds of potatoes will you need?":
    lambda n: n[1] / n[0] * n[6],
    "A potato recipe calls for {n} pounds of potatoes, {n}/{n} cup of sour cream, and {n}/{n} cup of chives. If you want to make {n} servings, how many pounds of potatoes will you need?":
    lambda n: n[0] * n[5],
    "A potato recipe that serves {n} calls for {n} pounds of potatoes, {n} cup of sour cream, and {n}/{n} cup of chives. How many pounds of potatoes do you need to make {n} servings?":
    lambda n: n[1] / n[0] * n[5],
    "A chef wants to make a giant potato pancake. A giant pancake requires {n}x the ingredients of a regular pancake. If her regular recipe makes {n} pancakes and uses {n} potatoes, how many potatoes does she need to make {n} giant pancakes?":
    lambda n: n[0] * n[2] / n[1] * n[3],
    "A recipe calls for {n}/{n} kg of potatoes to make potato soup. If you want to make {n}/{n} of the recipe, how many grams of potatoes will you need?":
    lambda n: n[0] / n[1] * n[2] / n[3] * 1000,
    "A recipe calls for {n} kg of potatoes to make potato soup. If you want to make {n}/{n} of the recipe, how many grams of potatoes will you need?":
    lambda n: n[0] * n[1] / n[2] * 1000,
    "A farmer grows two types of potatoes: red and green. The ratio of red potatoes to green potatoes is {n}:{n}. If there are {n} red potatoes, how many green potatoes are there?":
    lambda n: n[2] / n[0] * n[1],
    "A potato chef is creating a new recipe that requires a precise ratio of starch to moisture in the potatoes. If the ideal ratio is {n}:{n}, and the chef needs {n} grams of potatoes, how much starch in grams is required to satisfy the ideal ratio?":
    lambda n: n[2] * n[0] / (n[0] + n[1]),
    "A potato farm grows two types of potatoes: white and purple. The ratio of white potatoes to purple potatoes is {n}:{n}. If there are {n} white potatoes, how many purple potatoes are there?":
    lambda n: n[2] / n[0] * n[1],
    "A chef is making potato salad. She has {n} kg of boiled potatoes. If she wants to maintain a potato-to-mayo ratio of {n}:{n} and uses {n} grams of mayo per kg of potatoes, how many grams of mayo should she use?":
    lambda n: n[0] * n[3],
    "A potato farm grows two types of potatoes: red and yellow. The ratio of red potatoes to yellow potatoes is {n}:{n}. If they have {n} red potatoes, how many yellow potatoes do they have?":
    lambda n: n[2] / n[0] * n[1],
    "A potato supplier offers a discount of {n}% on a bag of potatoes that originally costs ${n}. How much money will you save if you buy {n} bags of potatoes at the discounted price?":
    lambda n: n[0] / 100 * n[1] * n[2],
    "A bag of {n} potatoes costs ${n}. How much does each potato cost individually?":
    lambda n: n[1] / n[0],
    "A bag of {n} potatoes costs ${n}.00. How much does each potato cost individually?":
    lambda n: n[1] / n[0],
    "If a sack of potatoes costs ${n}.00 and contains {n} potatoes, what is the cost of each potato?":
    lambda n: n[0] / n[1],
    "If a sack of potatoes costs ${n} and contains {n} potatoes, what is the cost of each potato?":
    lambda n: n[0] / n[1],
    "A farmer sells potatoes for ${n} per pound. If a customer buys {n} pounds of potatoes, how much will they pay?":
    lambda n: n[0] * n[1],
    "If {n} potatoes cost ${n}, how much do {n} potatoes cost?":
    lambda n: n[1] / n[0] * n[2],
    "If {n} potatoes cost ${n}.00, how much do {n} potatoes cost?":
    lambda n: n[1] / n[0] * n[2],
    "A grocery store has a sale on potatoes. You can buy {n} pounds of potatoes for ${n}. How much would {n} pounds of potatoes cost during this sale?":
    lambda n: n[1] / n[0] * n[2],
    "A potato field is in the shape of a square, and its side length is {n} meters. What is the total area of the potato field?":
    lambda n: n[0] ** 2,
    "A farmer has a field in the shape of a square where each side is {n} meters long. If the farmer wants to plant potatoes in the field, how many square meters of the field will be covered by potatoes?":
    lambda n: n[0] ** 2,
    "A potato field is in the shape of a rectangle, and its length is {n} meters while the width is {n} meters. What is the total area of the potato field?":
    lambda n: n[0] * n[1],
    "A potato field is in the shape of a parallelogram, and its base is {n} meters while the height is {n} meters. What is the total area of the potato field?":
    lambda n: n[0] * n[1],
    "A potato field is in the shape of a circle, and its radius is {n} meters. What is the total area of the potato field?":
    lambda n: 3.14 * n[0] ** 2,
    "A potato farmer has a circular field with a radius of {n} meters. If the farmer plants potatoes in the entire field, what is the total area covered by potatoes?":
    lambda n: 3.14 * n[0] ** 2,
    "A potato farmer has a right-angle triangular field with sides measuring {n} meters, {n} meters, and {n} meters. If the farmer plants potatoes in the entire field, what is the total area covered by potatoes?":
    lambda n: n[0] * n[1] / 2,
    "A potato farmer is planting potatoes in a rectangular field with a length of {n} meters and a width of {n} meters. If each potato plant requires an area of {n} square meters, how many potato plants can be planted in the entire field?":
    lambda n: n[0] * n[1] / n[2],
    "A potato farmer is planting potatoes in a circular field with a radius of {n} meters. If each potato plant requires an area of {n} square meters, how many potato plants can be planted in the entire field?":
    lambda n: 3.14 * n[0] ** 2 / n[1],
    "A farmer plants a potato field in the shape of a right triangle. The base of the triangle is {n} meters, and the height is {n} meters. If each square meter yields {n} kilograms of potatoes, how many kilograms of potatoes can be harvested?":
    lambda n: n[0] * n[1] / 2 * n[2],
    "A farmer has a triangular field of potatoes. The base of the triangle is {n} meters, the height is {n} meters, and the hypotenuse is the square root of the sum of the squares of the base and height. If each square meter yields {n} kilograms of potatoes, how many kilograms of potatoes can be harvested?":
    lambda n: n[0] * n[1] / 2 * n[2],
    "A potato field has dimensions of {n} meters by {n} meters. If the yield of potatoes per square meter is {n} kilograms, how many kilograms of potatoes can be harvested from the entire field?":
    lambda n: n[0] * n[1] * n[2],
    "A potato farmer is dividing a field into rectangular plots, each with an area of {n} square meters. If there are {n} plots in total, what is the total area of the field?":
    lambda n: n[0] * n[1],
    "A potato farmer is dividing a rectangular field into equal square plots. If the field has a length of {n} meters and a width of {n} meters, and each plot has an area of {n} square meters, how many plots can be created?":
    lambda n: n[0] * n[1] / n[2],
    "Emily has {n} kilograms of potatoes. She uses {n}/{n} of them to make potato chips, {n}/{n} of what's left to make mashed potatoes, and then donates half of what's left to charity. How many kilograms of potatoes does she have left?":
    lambda n: n[1] * (n[2] - (n[1] / n[2])) * (n[3] - (n[4] / n[3])) * 0.5,
    "Tom has a bag of potatoes. If he gives {n}/{n} of the potatoes to his neighbor, and then eats {n} potatoes, he has {n} potatoes left. How many potatoes were in the bag originally?":
    lambda n: (n[3] + n[2]) / (1 - n[0] / n[1]),
    "Alex has a bag of potatoes. If he gives {n}/{n} of the potatoes to his friend, and then eats {n} potatoes, he has {n} potatoes left. How many potatoes were in the bag originally?":
    lambda n: (n[3] + n[2]) / (1 - n[0] / n[1]),
    "If a potato is {n} centimeters long and you want to cut it into pieces that are each {n} centimeters long, how many pieces will you have?":
    lambda n: n[0] / n[1],
    "A potato is {n} centimeters long. If you cut it into pieces that are each {n} centimeters long, how many pieces will you have?":
    lambda n: n[0] / n[1],
    "A potato is {n} centimeters long. You cut it into pieces that are each {n} cm long. If you add number of sections that are {n}cm long, with the total number of sections, what is the result?":
    lambda n: n[0] // n[1] + -(-n[0] // n[1]),
    "Lucy is making french fries. She cuts each potato into {n} slices. If she uses {n} potatoes, how many slices does she have?":
    lambda n: n[0] * n[1],
    "Lucas is making potato chips. He slices each potato into {n} pieces. If he uses {n} potatoes, how many chips does he have?":
    lambda n: n[0] * n[1],
    "A chef is making a potato dish for a competition. The competition rules state that the dish must have exactly {n} potatoes in it. Each potato can be sliced into {n} equal pieces. How many slices does the chef need to meet these criteria?":
    lambda n: n[0] * n[1],
    "Farmer Joe has {n} potato seeds. He plants them in rows of {n}. How many rows does he have?":
    lambda n: n[0] / n[1],
    "Farmer Mia has {n} potato seeds. She plants them in rows of {n}. How many rows does she have?":
    lambda n: n[0] / n[1],
    "A farmer has a field of potatoes. If he plants {n} rows of potatoes, each row containing {n} potatoes, how many potatoes did he plant in total?":
    lambda n: n[0] * n[1],
    "A farmer planted {n} rows of potatoes. If each row contains {n} potatoes, how many potatoes did he plant in total?":
    lambda n: n[0] * n[1],
    "A potato farmer is planting potatoes in rows, and each row contains {n} potatoes. If the farmer has {n} rows, how many potatoes are planted in total?":
    lambda n: n[0] * n[1],
    "A farmer grows potatoes in a field. Each row of potatoes contains {n} potatoes, and there are {n} rows in the field. If each potato weighs {n} grams, what is the total weight, in kilograms, of the potatoes in the field?":
    lambda n: n[0] * n[1] * n[2] / 1000,
    "A potato farmer plants {n} rows of potatoes, and each row is {n} meters long. If each potato plant is spaced {n} meters apart, how many potato plants are there in each row?":
    lambda n: n[1] / n[2] + 1,
    "A farmer grows potatoes in a field. Each row of potatoes contains {n} potatoes, and there are {n} rows in the field. If each potato weighs {n} grams, what is the total weight of the potatoes in the field?":
    lambda n: n[0] * n[1] * n[2],
    "A potato is {n}% water by weight. If a potato weighs {n} grams when it's harvested, how much will it weigh after being dehydrated to remove all the water?":
    lambda n: n[1] * (1 - n[0] / 100),
    "A potato is {n}% water. If a potato weighs {n} grams, how many grams of water are in the potato?":
    lambda n: n[0] / 100 * n[1],
    "A potato is {n}% water by weight. If a potato weighs {n} grams when it's harvested, how many grams of water are in the potato?":
    lambda n: n[0] / 100 * n[1],
    "A potato is {n}% water by weight. If a potato weighs {n} grams when it's harvested, how much will it weigh after being dehydrated to remove all the water, and then rehydrated to its original weight?":
    lambda n: n[1],
    "A potato farm has four potato varieties: X, Y, Z, and W. Variety X makes up {n}% of the total, variety Y is {n}%, variety Z is {n}%, and variety W is {n}%. If you randomly select a potato from the farm, what is the probability of getting a variety Z potato?":
    lambda n: n[2] / 100,
    "There are {n} red potatoes, {n} yellow potatoes, and {n} purple potatoes in a basket. If you choose one potato at random, what is the probability that it will be a yellow potato?":
    lambda n: n[1] / (n[0] + n[1] + n[2]),
    "There are {n} red potatoes, {n} yellow potatoes, and {n} purple potatoes in a basket. If you choose one potato at random, what is the probability that it will be a red potato?":
    lambda n: n[0] / (n[0] + n[1] + n[2]),
    "A potato researcher is studying the time it takes for potatoes to sprout. If the sprouting time follows an exponential distribution with a mean of {n} days, what is the probability that a potato will sprout within the first {n} days?":
    lambda n: 1 - 2.718 ** (-n[1] / n[0]),
    "A potato-themed race has three stages: peeling, slicing, and frying. If the probability of successfully completing each stage is {n}, what is the overall probability of successfully finishing the entire race?":
    lambda n: n[0] ** 3,
    "In a potato genetics experiment, the probability of a seed producing a purple potato plant is {n}/{n}. If a farmer plants {n} seeds, what is the probability that at least one of the seeds will result in a purple potato plant?":
    lambda n: 1 - (1 - n[0] / n[1]) ** n[2],
    "A potato farmer is experimenting with a new planting technique. If the success rate for the traditional method is {n}%, and the new technique claims to increase the success rate by {n}%, what is the success rate with the new technique?":
    lambda n: n[0] * (1 + n[1] / 100),
    "A potato chef is experimenting with a new cooking technique. If the success rate for the traditional method is {n}%, and the new technique claims to double the success rate, what is the success rate with the new technique?":
    lambda n: min(100, n[0] * 2),
    "Maria wants to make mashed potatoes for her family. She needs {n} potatoes to make enough. If each potato weighs {n} grams, how many grams of potatoes will she use?":
    lambda n: n[0] * n[1],
    "It takes {n} minutes to plant one potato. How many minutes will it take to plant {n} potatoes?":
    lambda n: n[0] * n[1],
    "A potato race is organized where participants have to carry {n} potatoes in each hand. If there are {n} participants in the race, how many potatoes are being carried in total?":
    lambda n: n[0] * 2 * n[1],
    "A potato farmer harvests {n} kilograms of potatoes per acre. If the farmer has a field of {n} acres, how many kilograms of potatoes will be harvested?":
    lambda n: n[0] * n[1],
    "A potato supplier delivers {n} pounds of potatoes to a restaurant. If the chef wants to make potato dishes using {n} pounds of potatoes per dish, how many dishes can the chef make?":
    lambda n: n[0] / n[1],
    "In a factory, they make potato chips. Each potato makes {n} chips. If they use {n} potatoes, how many chips will they produce?":
    lambda n: n[0] * n[1],
    "A group of friends wants to buy potatoes for a big fry-up. If each person wants {n}/{n} kilogram of potatoes, and there are {n} people, how many kilograms of potatoes do they need?":
    lambda n: n[0] / n[1] * n[2],
    "A group of friends wants to buy potatoes for a big barbecue. If each person wants {n}/{n} kilogram of potatoes, and there are {n} people, how many kilograms of potatoes do they need?":
    lambda n: n[0] / n[1] * n[2],
    "Sarah harvested {n} potatoes from her garden. She gave {n}/{n} of them to her friend. How many potatoes did she give to her friend?":
    lambda n: n[0] * n[1] / n[2],
    "Lisa harvested {n} potatoes from her garden. She gave {n}/{n} of them to her friend. How many potatoes did she give to her friend?":
    lambda n: n[0] * n[1] / n[2],
    "There are {n} potatoes, and {n} friends want to share them equally. How many potatoes will each friend get?":
    lambda n: n[0] / n[1],
    "A group of friends decides to have a mashed potato eating contest. If each friend can consume {n} kilograms of mashed potatoes, and there are {n} friends participating, how many kilograms of mashed potatoes will be consumed in total?":
    lambda n: n[0] * n[1],
    "A potato processing plant produces {n} bags of potato chips. Each bag contains {n} grams of chips. If {n}% of the bags are sold in the morning, {n}% in the afternoon, and the rest in the evening, how many grams of chips are sold in the evening?":
    lambda n: n[0] * n[1] * (1 - (n[2] + n[3]) / 100),
    "A potato processing plant produces {n} bags of potato chips. Each bag contains a random number of chips between {n} and {n}, with a uniform distribution. What is the expected total number of chips produced by the plant?":
    lambda n: n[0] * (n[1] + n[2]) / 2,
    "A bag of potatoes contains {n} potatoes. If you buy {n} bags, how many potatoes do you have in total?":
    lambda n: n[0] * n[1],
    "Sarah bought {n} kilograms of potatoes. She used {n}/{n} of them to make French fries. How many kilograms of potatoes did she use?":
    lambda n: n[0] * n[1] / n[2],
    "In a potato-growing competition, the winning potato weighs {n} kilograms. If the winning potato is {n}% heavier than the second-place potato, how much does the second-place potato weigh?":
    lambda n: n[0] / (1 + n[1] / 100),
    "Lisa wants to make potato wedges for a party. If she needs {n} potatoes to make {n} wedges, how many wedges can she make with {n} potatoes?":
    lambda n: n[1] / n[0] * n[2],
    "A potato astronaut is on a mission to Mars, and the journey takes {n} months. If the astronaut consumes {n} kilograms of dehydrated mashed potatoes each month, how many kilograms of mashed potatoes are needed for the entire mission?":
    lambda n: n[0] * n[1],
    "A potato truck can carry {n} kilograms of potatoes. If a farm has {n} tonnes of potatoes to transport, how many truckloads of potatoes will be needed, rounded up?":
    lambda n: -(-(n[1] * 1000) // n[0]),
    "A potato factory produces potato chips. If {n}% of the chips are flavored, and they produce {n} chips, how many are flavored?":
    lambda n: n[0] / 100 * n[1],
    "A potato factory produces potato chips. If {n}% of the chips are spicy, and they produce {n} chips, how many are spicy?":
    lambda n: n[0] / 100 * n[1],
    "At a potato-themed party, each guest is given a bag containing {n} different types of potato chips. If there are {n} guests at the party, how many individual potato chips are distributed?":
    lambda n: n[0] * n[1],
    "A potato weighs {n} grams. If you need {n} kilograms of potatoes to make a casserole, how many potatoes do you need?":
    lambda n: n[1] * 1000 / n[0],
    "A potato farm has {n} potato plants. Each plant produces {n} potatoes. How many potatoes can the farm harvest?":
    lambda n: n[0] * n[1],
    "A potato farm has three potato varieties: A, B, and C. Variety A makes up {n}% of the total, variety B is {n}%, and variety C is {n}%. If variety A potatoes weigh {n} grams each, variety B potatoes weigh {n} grams each, and variety C potatoes weigh {n} grams each, what is the average weight of a potato randomly selected from the farm?":
    lambda n: (n[0] * n[3] + n[1] * n[4] + n[2] * n[5]) / 100,
    "A potato farm has four potato varieties: A, B, C, and D. Variety A makes up {n}% of the total, variety B is {n}%, variety C is {n}%, and variety D is {n}%. If variety A potatoes weigh {n} grams each, variety B potatoes weigh {n} grams each, variety C potatoes weigh {n} grams each, and variety D potatoes weigh {n} grams each, what is the average weight of a potato randomly selected from the farm?":
    lambda n: (n[0] * n[4] + n[1] * n[5] + n[2] * n[6] + n[3] * n[7]) / 100,
    "What is the average weight of a potato randomly selected from a farm with the following potato varieties and weights: A ({n}%, {n}g), B ({n}%, {n}g), C ({n}%, {n}g), D ({n}%, {n}g), E ({n}%, {n}g), F ({n}%, {n}g), G ({n}%, {n}g)?":
    lambda n: sum(n[i] * n[i + 1] for i in range(0, 14, 2)) / 100,
    "A potato supplier has three trucks carrying potatoes. Truck A has {n} pounds of potatoes, truck B has {n} pounds, and truck C has {n} pounds. If they combine the potatoes, what is the total weight of the potatoes in kilograms?":
    lambda n: (n[0] + n[1] + n[2]) * 0.45359237,
    "Farmer Ryan has {n} potatoes. He packs them into bags, with {n} potatoes in each bag. How many bags does he have?":
    lambda n: n[0] / n[1],
    "A store sells potatoes in bags of {n}. If they have {n} potatoes, how many bags can they fill?":
    lambda n: n[1] // n[0],
    "A potato farm harvested {n} pounds of potatoes. If they can fill {n}-pound bags, how many bags can they fill?":
    lambda n: n[0] // n[1],
    "A chef is making potato-based sculptures for an art exhibit. Each sculpture requires {n} potatoes. The chef has {n} potatoes, but {n}% of them are irregularly shaped and can't be used for sculpting. How many sculptures can the chef create?":
    lambda n: int(n[1] * (1 - n[2] / 100) // n[0]),
    "A potato enthusiast has a collection of {n} different potato varieties. If they decide to plant {n}% of their collection, how many unique potato varieties will be planted?":
    lambda n: n[0] * n[1] / 100,
    "A farmer has a field with {n} potatoes, but {n}% of them are spoiled and not suitable for sale. How many potatoes can the farmer sell?":
    lambda n: n[0] * (1 - n[1] / 100),
    "Jane wants to make mashed potatoes for her family. She needs {n} potatoes to make enough. If each potato weighs {n} grams, how many grams of potatoes will she use?":
    lambda n: n[0] * n[1],
    "A chef is making loaded baked potatoes. She has {n} kg of cheese. If she wants to add {n} grams of cheese to each potato, how many potatoes can she prepare?":
    lambda n: n[0] * 1000 / n[1],
    "A potato factory produces {n} kilograms of potato chips every day. If they operate for {n} days in a month, how many kilograms of potato chips do they produce in a month?":
    lambda n: n[0] * n[1],
    "In a potato-themed competition, participants are given a {n}-meter potato sack race. If each participant uses a {n}-meter potato sack, how many hops will they need to reach the finish line?":
    lambda n: n[0] / n[1],
    "At a potato-themed carnival, a game involves tossing potatoes into baskets. If each basket can hold {n} potatoes, and there are {n} baskets, how many potatoes are needed to fill all the baskets?":
    lambda n: n[0] * n[1],
    "A potato researcher is comparing the growth rates of six potato varieties labeled A to F. If Variety A grows at {n} cm/day, Variety B at {n} cm/day, Variety C at {n} cm/day, Variety D at {n} cm/day, Variety E at {n} cm/day, Variety F at {n} cm/day, how long will it take the slowest growing variety to reach {n}cm?":
    lambda n: n[6] / min(n[:6]),
    "A potato researcher is studying the growth rates of two potato varieties. If Variety A has a growth rate of {n} centimeters per day and Variety B has a growth rate of {n} centimeters per day, how many days will it take for the two varieties to be over {n}cm tall?":
    lambda n: n[2] / min(n[0], n[1]),
    "A potato-shaped balloon is inflated with helium at a rate of {n} cubic meters per minute. If the balloon starts with a volume of {n} cubic meter, how long will it take for the balloon to reach a volume of {n} cubic meters?":
    lambda n: (n[2] - n[1]) / n[0],
    "A potato truck has {n} potatoes on board. If each potato weighs {n} grams, what is the total weight of the potatoes in kilograms?":
    lambda n: n[0] * n[1] / 1000,
    "A potato field is divided into {w} equal sections. If each section has {n} potato plants, how many potato plants are there in total?":
    lambda n: n[0] * n[1],
    "A potato factory produces {n} potato chips per minute. If the factory operates for {n} hours a day, how many potato chips are produced in a day?":
    lambda n: n[0] * n[1] * 60,
    "A potato farmer is stacking sacks of potatoes in a pyramid shape. If each layer has one less sack than the layer below it, and the pyramid has {n} layers, how many sacks are in the entire pyramid?":
    lambda n: n[0] * (n[0] + 1) // 2,
    "A potato supplier delivers {n} pounds of potatoes to a restaurant. The chef wants to create potato dishes using the potatoes. If each dish requires {n} pounds of potatoes and each dish sells for ${n}, how much revenue can the chef generate if all the potatoes are used?":
    lambda n: (n[0] // n[1]) * n[2],
    "Emily bought {n} kilograms of potatoes. She used {n}/{n} of them to make mashed potatoes. How many kilograms of potatoes did she use?":
    lambda n: n[0] * n[1] / n[2],
    "A chef has {n} bags of potatoes, each weighing {n} kilograms. If she uses {n}/{n} of the potatoes, how many kilograms of potatoes does she use?":
    lambda n: n[0] * n[1] * n[2] / n[3],
    "A potato-shaped pool has a length of {n} meters, a width of {n} meters, and a depth that varies from {n} meters at one end to {n} meters at the other end. What is the total volume of the pool?":
    lambda n: n[0] * n[1] * (n[2] + n[3]) / 2,
    "A potato weighs {n} grams. If you need {n} kilograms of potatoes to make a stew, how many potatoes do you need?":
    lambda n: n[1] * 1000 / n[0],
    "A potato supplier delivers sacks of potatoes to a restaurant. Each sack contains {n} kilograms of potatoes. If the restaurant receives {n} sacks, how many kilograms of potatoes did they receive in total?":
    lambda n: n[0] * n[1],
    "A potato-shaped balloon is filled with a gas that expands at a rate of {n} liters per second. If the balloon starts with a volume of {n} liters, how long will it take for the balloon to reach a volume of {n} liters?":
    lambda n: (n[2] - n[1]) / n[0],
    "In a potato-themed crossword puzzle, there are {n} horizontal and {n} vertical potato-related clues. If each clue represents a unique word, how many words are in the crossword puzzle?":
    lambda n: n[0] + n[1],
    "A grocery store has {n} sacks of potatoes, and each sack contains {n} potatoes. How many potatoes does the store have in total?":
    lambda n: n[0] * n[1],
    "A potato weighs {n} grams. If you need {n} kilogram of potatoes to make a stew, exactly how many potatoes do you need?":
    lambda n: n[1] * 1000 / n[0],
    "A farmer has {w} fields of potatoes. Field A has {n} potatoes, and Field B has {w} times as many potatoes as Field A. How many potatoes are there in both fields?":
    lambda n: n[0] * (n[2] + 1),
    "A farmer has {w} fields of potatoes. Field A has {n} potatoes, and Field B has {w} as many potatoes as Field A. How many potatoes are there in both fields?":
    lambda n: n[0] * (n[1] + 1),
    "A potato clock is powered by the electrochemical reaction between zinc and copper electrodes. If the potato clock produces a current of {n} amperes for {n} hours, how much electric charge is generated?":
    lambda n: n[0] * n[1] * 3600,
    "A chef is making a potato-based dessert. The recipe calls for {n} potatoes, but the chef only has {n}. Each potato can be replaced with a potato substitute, but using a substitute decreases the final score by {n}%. If the chef wants to maximize the score, how many potato substitutes should they use?":
    lambda n: n[0] - n[1],
    "A bag has {n} red potatoes and {n} golden potatoes. If you draw two potatoes without replacement, what is the probability that both are golden potatoes?":
    lambda n: (n[1] / (n[0] + n[1])) * ((n[1] - 1) / (n[0] + n[1] - 1)),
    "A bin holds {n} potatoes, each averaging {n} kilograms. What is the total weight in kilograms of the filled bin?":
    lambda n: n[0] * n[1],
    "A farm grows three potato varieties: {n}% weigh {n} grams, {n}% weigh {n} grams, and {n}% weigh {n} grams. What is the average weight of a randomly chosen potato?":
    lambda n: (n[0] * n[1] + n[2] * n[3] + n[4] * n[5]) / 100,
    "A farmer fills {n} baskets with potatoes. Each basket holds {n} potatoes, and {n} baskets spill half their contents. How many potatoes remain in the baskets?":
    lambda n: n[0] * n[1] - n[2] * n[1] * 0.5,
    "A farmer harvests {n} kilograms of potatoes and packs them into crates that hold {n} kilograms each. How many full crates can be packed?":
    lambda n: n[0] // n[1],
    "A farmer harvests {n} kilograms of potatoes and packs them into crates that hold {n} kilograms each. How many full crates can the farmer make?":
    lambda n: n[0] // n[1],
    "A fertilizer recommends {n} grams per square meter. If a rectangular potato plot is {n} meters by {n} meters, how many grams of fertilizer are needed?":
    lambda n: n[0] * n[1] * n[2],
    "A market sells {n} potatoes at ${n} each during a weekend fair. How many dollars of revenue do the potatoes generate?":
    lambda n: n[0] * n[1],
    "A mash blend uses {n} kilograms of russet potatoes and {n} kilograms of Yukon Golds. If {n}% of the total mix is trimmed as waste, how many kilograms of usable potatoes remain?":
    lambda n: (n[0] + n[1]) * (1 - n[2] / 100),
    "A mash recipe uses {n} kilograms of potatoes and {n} grams of butter. Scaling to serve {n}% more people, how many kilograms of potatoes are needed?":
    lambda n: n[0] * (1 + n[2] / 100),
    "A potato field has {n} rows, each {n} meters long, with potato plants spaced every {n} meters. If each plant yields {n} kilograms of potatoes, how many kilograms are harvested in total?":
    lambda n: n[0] * (n[1] / n[2]) * n[3],
    "A potato grader outputs {n} potatoes per minute for {n} minutes, then slows to {n} per minute for the next {n} minutes. How many potatoes are graded in total?":
    lambda n: n[0] * n[1] + n[2] * n[3],
    "A potato stew recipe uses {n}/{n} cup of herbs for a total yield of {n} kilograms of stew. If you only want to prepare {n} servings, and each serving weighs {n} grams, how many cups of herbs should you use?":
    lambda n: (n[0] / n[1]) * (n[3] * n[4] / 1000) / n[2],
    "A rectangular potato field measures {n} meters by {n} meters. If plants are placed every {n} meters in both directions, how many potato plants fit in the field?":
    lambda n: (n[0] / n[2]) * (n[1] / n[2]),
    "A seed potato program ships {n} seed potatoes. If {n}% fail sprouting and {n}% more are culled for disease, how many viable seed potatoes remain?":
    lambda n: n[0] * (1 - n[1] / 100) * (1 - n[2] / 100),
    "A storage pile of {n} kilograms of potatoes increases in weight by {n}% each week due to moisture gain. After {n} weeks, what is the total weight in kilograms?":
    lambda n: n[0] * (1 + n[1] / 100) ** n[2],
    "Fresh potatoes weigh {n} kilograms at {n}% water. After dehydrating to {n}% water, what is their final weight in kilograms?":
    lambda n: n[0] * (1 - n[1] / 100) / (1 - n[2] / 100),
    "{w} potatoes are cut into {n} wedges each, but {n}% of the wedges burn. How many good wedges remain?":
    lambda n: n[0] * n[2] * (1 - (n[1] / 100)),
    "Packers fill {n} sacks with {n} potatoes each. If {n}% of the potatoes are damaged and removed, how many undamaged potatoes remain?":
    lambda n: n[0] * n[1] * (1 - n[2] / 100),
    "Potato starch slurry is mixed at a {n}:{n} water-to-starch ratio by volume. If you need {n} liters of slurry, how many liters of starch are required?":
    lambda n: n[2] * n[1] / (n[0] + n[1]),
    "Roasting a batch of potatoes causes an {n}% weight loss. If you start with {n} kilograms of potatoes, what is the cooked weight after roasting?":
    lambda n: n[1] * (1 - n[0] / 100),
    "A potato battery powers a {n}-volt circuit at {n} amperes for {n} hours. How many watt-hours of energy does the potato battery deliver?":
    lambda n: n[0] * n[1] * n[2],
    "A mashed potato recipe uses {n} kilograms of potatoes to serve {n} people. How many kilograms of potatoes are needed to serve {n} people with the same portion size?":
    lambda n: n[0] / n[1] * n[2],
    "A farmer stores {n} kilograms of potatoes for winter. If they lose {n}% of their weight due to dehydration, what is the remaining weight?":
    lambda n: n[0] * (1 - n[1] / 100),
    "Potato prices rise {n}% each quarter. If a potato costs ${n} now, what is the price after {w} quarters of increases?":
    lambda n: n[1] * ((n[0] / 100) ** n[2]),
    "An irrigation hose delivers {n} liters of water per minute to potato rows. How many liters are used during a {n}-minute watering?":
    lambda n: n[0] * n[1],
}
