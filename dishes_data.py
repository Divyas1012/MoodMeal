# dishes_data.py
"""Curated catalog of 108+ Bengaluru & Indian dishes mapped to the 6 MoodMeal emotions."""

_IMG_RAMEN = '/static/image/food/picy_ramen.jpg'
_IMG_BOWL = '/static/image/food/healthy_bowl.jpg'
_IMG_COMFORT = '/static/image/food/mac_cheese.jpeg'
_IMG_SMOOTHIE = '/static/image/food/tropical_smoothie.jpg'
_IMG_DESSERT = '/static/image/food/chocolate_cake.jpeg'

_HOTELS = [
    ('MTR — Lalbagh Road', '1.8 km', '20–25 min'),
    ('Truffles — Indiranagar', '2.4 km', '22–28 min'),
    ('Meghana Foods — Koramangala', '3.1 km', '25–30 min'),
    ('Sante Spa Cuisine — Indiranagar', '2.1 km', '22–26 min'),
    ('Vidyarthi Bhavan — Basavanagudi', '2.9 km', '25–32 min'),
]

# (name, price_inr, img, moods, tag, desc, why_good)
_RAW_DISHES = [
    # --- South Indian & Bengaluru Classics (20) ---
    ('Masala Dosa', 140, _IMG_COMFORT, ['happy', 'neutral', 'relaxed'], 'Crispy classic', 'Golden fermented crepe stuffed with spiced potato palya.', 'Fermented rice-lentil batter supports gut health and steady mood energy.'),
    ('Rava Dosa', 150, _IMG_COMFORT, ['neutral', 'relaxed'], 'Light crunch', 'Crisp semolina crepe studded with cumin, pepper, and curry leaves.', 'Warm spices like cumin and pepper aid digestion and keep focus light.'),
    ('Benne Masala Dosa', 165, _IMG_COMFORT, ['happy', 'sad', 'crying'], 'Soulful warmth', 'Butter-roasted Davangere-style dosa with chutney and aloo.', 'Warm comforting carbs and ghee provide immediate soothing satisfaction.'),
    ('Set Dosa with Sagu', 135, _IMG_COMFORT, ['relaxed', 'exhausted', 'neutral'], 'Soft comfort', 'Three fluffy spongy dosas paired with mixed vegetable sagu.', 'Soft, easy-to-digest fermented grains recharge tired bodies gently.'),
    ('Idli Vada Sambar', 120, _IMG_BOWL, ['neutral', 'exhausted', 'relaxed'], 'Balanced start', 'Steamed rice cakes and crisp lentil vada soaked in warm sambar.', 'Steamed lentils offer clean plant protein and calm, lasting fuel.'),
    ('Ragi Mudde & Bassaru', 180, _IMG_BOWL, ['exhausted', 'neutral'], 'Strength meal', 'Traditional finger-millet balls with nutrient-rich lentil broth.', 'Calcium- and iron-rich ragi combats fatigue and stabilizes energy.'),
    ('Bisi Bele Bath', 160, _IMG_BOWL, ['sad', 'crying', 'exhausted', 'relaxed'], 'One-pot hug', 'Spiced rice, lentils, tamarind, and veggies topped with boondi.', 'Warm lentil-rice bowls raise serotonin gently and comfort tough days.'),
    ('Curd Rice (Thayir Sadam)', 130, _IMG_COMFORT, ['sad', 'crying', 'relaxed', 'exhausted'], 'Cooling calm', 'Tempered yogurt rice with pomegranate, ginger, and curry leaves.', 'Probiotic curd cools stress hormones and calms the gut-brain axis.'),
    ('Lemon Rice', 125, _IMG_BOWL, ['happy', 'neutral'], 'Zesty lift', 'Fragrant turmeric rice tossed with fresh lemon, peanuts, and chilies.', 'Bright citrus aroma refreshes the senses and lifts mid-day energy.'),
    ('Puliogare (Tamarind Rice)', 135, _IMG_BOWL, ['happy', 'neutral', 'relaxed'], 'Tangy joy', 'Temple-style tangy tamarind rice with roasted sesame and peanuts.', 'Tangy spices awaken the palate and deliver steady afternoon energy.'),
    ('Pongal (Ven Pongal)', 140, _IMG_COMFORT, ['relaxed', 'sad', 'crying', 'exhausted'], 'Gentle warmth', 'Slow-cooked rice and moong dal tempered with black pepper and ghee.', 'Soothing warm textures ease nervous tension and replenish low stamina.'),
    ('Rava Kesari Bath', 110, _IMG_DESSERT, ['sad', 'crying', 'happy'], 'Sweet glow', 'Saffron-infused semolina dessert topped with roasted cashews.', 'Saffron compounds are linked with gentler moods and emotional warmth.'),
    ('Upma with Coconut Chutney', 115, _IMG_COMFORT, ['neutral', 'exhausted'], 'Warm simple', 'Savory roasted semolina cooked with veggies and mustard seeds.', 'Quick, gentle carbohydrates restore energy when feeling drained.'),
    ('Maddur Vada', 110, _IMG_COMFORT, ['happy', 'relaxed'], 'Evening crisp', 'Crunchy onion-spiced lentil fritters ideal with warm filter coffee.', 'Satisfying savory crunch pairs well with relaxed evening unwind time.'),
    ('Appam with Veg Stew', 195, _IMG_BOWL, ['relaxed', 'sad', 'exhausted'], 'Velvet comfort', 'Lacy fermented hoppers served with mild coconut vegetable stew.', 'Coconut milk fats soothe inflammation and calm tired nerves.'),
    ('Neer Dosa with Korma', 180, _IMG_COMFORT, ['relaxed', 'neutral'], 'Delicate bite', 'Paper-thin coastal rice crepes served with aromatic korma.', 'Feather-light texture nourishes without making you feel sluggish.'),
    ('Pesarattu (Moong Dosa)', 155, _IMG_BOWL, ['neutral', 'exhausted', 'happy'], 'Protein crisp', 'Whole green-gram crepe served with tangy ginger chutney.', 'High plant protein and folate sharpen clarity and fight exhaustion.'),
    ('Kharabath', 120, _IMG_COMFORT, ['neutral', 'exhausted'], 'Spiced start', 'Bengaluru-style spiced rava cooked with veggies and ghee.', 'Warm breakfast spices gently stimulate circulation and alertness.'),
    ('Medu Vada Chaat', 145, _IMG_COMFORT, ['happy', 'relaxed'], 'Playful crunch', 'Crispy vadas drizzled with curd, tamarind, and mint chutney.', 'Vibrant sweet-tangy flavors celebrate happy, upbeat moods.'),
    ('Mysore Masala Dosa', 160, _IMG_COMFORT, ['happy', 'neutral'], 'Bold zest', 'Crisp dosa smeared with spicy red garlic chutney and potato.', 'Garlic and mild chili release endorphins for an upbeat spark.'),

    # --- North Indian Curries & Meals (20) ---
    ('Paneer Butter Masala & Naan', 290, _IMG_COMFORT, ['sad', 'crying', 'happy', 'relaxed'], 'Creamy comfort', 'Soft cottage cheese simmered in buttery tomato-cashew gravy.', 'Rich comfort fats and warm spices create genuine emotional soothing.'),
    ('Dal Makhani & Jeera Rice', 260, _IMG_COMFORT, ['sad', 'crying', 'relaxed', 'exhausted'], 'Slow comfort', 'Overnight slow-simmered black lentils with aromatic cumin rice.', 'Iron- and protein-rich lentils rebuild stamina and comfort deeply.'),
    ('Chole Bhature', 230, _IMG_COMFORT, ['happy', 'sad'], 'Hearty joy', 'Spiced chickpea curry paired with fluffy golden fried bread.', 'Chickpeas contain tryptophan that supports natural serotonin balance.'),
    ('Rajma Chawal', 220, _IMG_BOWL, ['sad', 'crying', 'exhausted', 'relaxed'], 'Home hug', 'Classic red kidney bean curry served over steaming basmati rice.', 'Nostalgic lentil-and-rice warmth offers instant emotional grounding.'),
    ('Palak Paneer & Roti', 270, _IMG_BOWL, ['neutral', 'exhausted', 'relaxed'], 'Iron boost', 'Paneer cubes folded into vibrant spinach gravy with whole wheat roti.', 'Spinach folate and iron directly combat mental and physical fatigue.'),
    ('Kadai Paneer', 280, _IMG_RAMEN, ['happy', 'neutral'], 'Vibrant spice', 'Paneer tossed with bell peppers, crushed coriander, and tomatoes.', 'Bold bell peppers add vitamin C to keep moods bright and steady.'),
    ('Aloo Gobi & Phulka', 210, _IMG_BOWL, ['neutral', 'relaxed'], 'Homestyle calm', 'Turmeric-spiced cauliflower and potato with soft whole-wheat rotis.', 'Gentle turmeric helps calm inflammation and keeps focus clear.'),
    ('Hyderabadi Veg Biryani', 275, _IMG_BOWL, ['happy', 'exhausted'], 'Aromatic feast', 'Layered saffron basmati rice cooked with spiced veggies and raita.', 'Aromatic cardamom and saffron lift low energy and celebrate joy.'),
    ('Hyderabadi Chicken Biryani', 320, _IMG_RAMEN, ['happy', 'exhausted'], 'Royal energy', 'Fragrant slow-cooked dum biryani served with mirchi ka salan.', 'Protein-rich chicken and saffron rice restore energy deeply.'),
    ('Butter Chicken & Garlic Naan', 340, _IMG_COMFORT, ['sad', 'crying', 'happy', 'relaxed'], 'Silky warmth', 'Tender chicken simmered in velvety spiced tomato butter sauce.', 'Classic warm richness releases feel-good endorphins after tough days.'),
    ('Dal Tadka & Steamed Rice', 210, _IMG_BOWL, ['neutral', 'relaxed', 'exhausted', 'sad'], 'Simple peace', 'Yellow lentils tempered with garlic, cumin, and ghee over rice.', 'Light, soothing protein calms digestion and steadies mood.'),
    ('Malai Kofta', 295, _IMG_COMFORT, ['sad', 'crying', 'happy'], 'Velvet treat', 'Soft paneer-potato dumplings in sweet cashew-cream gravy.', 'Smooth creamy textures gently comfort stressed and tearful moments.'),
    ('Bhindi Masala & Roti', 215, _IMG_BOWL, ['neutral', 'relaxed'], 'Crisp balance', 'Sauteed okra tossed with onions, amchur, and warm spices.', 'High-fiber greens regulate blood sugar for even emotional balance.'),
    ('Chana Masala Bowl', 225, _IMG_BOWL, ['exhausted', 'neutral'], 'Sustained fuel', 'Protein-packed chickpeas in tangy tomato-ginger sauce.', 'Complex carbs and iron fight afternoon slumps reliably.'),
    ('Shahi Paneer', 295, _IMG_COMFORT, ['happy', 'relaxed', 'sad'], 'Royal comfort', 'Paneer cooked in fragrant saffron, almond, and cardamom gravy.', 'Warm nuts and saffron nourish the nervous system calmly.'),
    ('Veg Pulao with Raita', 220, _IMG_BOWL, ['neutral', 'relaxed'], 'Light fragrance', 'Basmati rice gently cooked with peas, carrots, and whole spices.', 'Unfussy balanced meal keeps minds calm and focused.'),
    ('Tandoori Paneer Tikka', 265, _IMG_RAMEN, ['happy', 'neutral'], 'Smoky zest', 'Char-grilled spiced paneer skewers served with fresh mint chutney.', 'High-protein char-grilled bites boost alertness without heaviness.'),
    ('Chicken Tikka Masala', 330, _IMG_RAMEN, ['happy', 'exhausted'], 'Bold warmth', 'Smoky grilled chicken simmered in spiced cream tomato sauce.', 'Warm protein and spices replenish energy and mood fast.'),
    ('Aloo Paratha with Curd', 175, _IMG_COMFORT, ['sad', 'crying', 'exhausted', 'relaxed'], 'Morning hug', 'Whole-wheat flatbread stuffed with spiced potato and butter.', 'Nostalgic warm stuffed paratha feels grounding on tiring days.'),
    ('Paneer Paratha with Pickle', 195, _IMG_COMFORT, ['exhausted', 'happy'], 'Protein stack', 'Golden flatbread packed with seasoned cottage cheese.', 'Steady protein keeps you full and focused for hours.'),

    # --- Bowls, Salads & Healthy Eats (18) ---
    ('Fresh Buddha Bowl', 295, _IMG_BOWL, ['happy', 'neutral', 'relaxed'], 'Clear clarity', 'Crisp greens, quinoa, and avocado keep energy bright and steady.', 'Leafy greens supply folate for dopamine balance and bright mood.'),
    ('Golden Turmeric Rice Bowl', 320, _IMG_BOWL, ['neutral', 'exhausted', 'relaxed', 'happy'], 'Grounding energy', 'Slow-release sweet potato and warm spices restore steady focus.', 'Complex carbs and turmeric reduce fatigue and inflammation.'),
    ('Quinoa Power Bowl', 310, _IMG_BOWL, ['exhausted', 'neutral', 'happy'], 'Stamina boost', 'Protein-packed quinoa with roasted veggies and pumpkin seeds.', 'Magnesium-rich pumpkin seeds support calm, sustained stamina.'),
    ('Mediterranean Falafel Bowl', 305, _IMG_BOWL, ['happy', 'neutral'], 'Sunny balance', 'Crispy chickpea falafel with hummus, olives, and cucumber.', 'Healthy fats and fiber stabilize mood and brighten energy.'),
    ('Grilled Chicken Salad', 315, _IMG_BOWL, ['neutral', 'exhausted'], 'Lean clarity', 'Herb-grilled chicken over crisp greens with lemon vinaigrette.', 'Lean tyrosine-rich protein sharpens concentration and alertness.'),
    ('Avocado Toast & Poached Egg', 260, _IMG_BOWL, ['relaxed', 'happy', 'neutral'], 'Omega lift', 'Multigrain sourdough layered with smashed avocado and egg.', 'Healthy monounsaturated fats and B-vitamins nourish brain mood.'),
    ('Teriyaki Tofu Rice Bowl', 290, _IMG_BOWL, ['neutral', 'relaxed'], 'Savory zen', 'Glazed tofu with steamed broccoli over warm brown rice.', 'Balanced soy protein and slow carbs keep energy steady.'),
    ('Spinach & Corn Soup', 190, _IMG_BOWL, ['sad', 'crying', 'exhausted', 'relaxed'], 'Warm sip', 'Silky green soup packed with tender sweet corn and garlic.', 'Warm liquid comfort hydrates and eases tension gently.'),
    ('Tomato Basil Soup', 185, _IMG_RAMEN, ['sad', 'crying', 'relaxed'], 'Classic soothe', 'Roasted ripe tomatoes blended with fresh basil and cream.', 'Lycopene-rich warm tomato soup feels soothing and grounding.'),
    ('Hot & Sour Veg Soup', 195, _IMG_RAMEN, ['exhausted', 'sad'], 'Wake-up warmth', 'Peppery broth loaded with mushrooms, tofu, and crisp veggies.', 'Warm peppery broth wakes up sluggish senses gently.'),
    ('Sweet Corn Chicken Soup', 210, _IMG_BOWL, ['sad', 'crying', 'exhausted'], 'Gentle heal', 'Soothing golden broth with shredded chicken and sweet corn.', 'Comforting warm protein helps restore tired spirits.'),
    ('Greek Yogurt Berry Bowl', 220, _IMG_SMOOTHIE, ['happy', 'relaxed', 'exhausted'], 'Cool fresh', 'Thick yogurt topped with berries, honey, and crunchy granola.', 'Probiotics and berry antioxidants promote brighter emotional balance.'),
    ('Acai Smoothie Bowl', 290, _IMG_SMOOTHIE, ['happy', 'exhausted'], 'Antioxidant lift', 'Chilled acai blend topped with banana, kiwi, and chia seeds.', 'Omega-3 chia seeds and berries energize mood naturally.'),
    ('Oatmeal with Berries', 200, _IMG_COMFORT, ['relaxed', 'sad', 'crying', 'neutral'], 'Calm start', 'Warm rolled oats topped with mixed berries and toasted almonds.', 'Warm oats release serotonin slowly for gentle calm.'),
    ('Peanut Butter Banana Toast', 170, _IMG_COMFORT, ['exhausted', 'happy'], 'Quick energy', 'Whole-grain toast topped with natural peanut butter and banana.', 'Potassium and B6 from banana help fight tiredness quickly.'),
    ('Moong Dal Khichdi', 205, _IMG_BOWL, ['sad', 'crying', 'exhausted', 'relaxed'], 'Deep comfort', 'Soft yellow lentil and rice porridge finished with warm ghee.', 'Lightest comforting meal that calms digestion and nerves.'),
    ('Caesar Salad with Croutons', 265, _IMG_BOWL, ['neutral', 'relaxed'], 'Crisp bite', 'Romaine lettuce tossed with parmesan, lemon dressing, and crunch.', 'Refreshing light lunch keeps afternoon focus sharp.'),
    ('Roasted Beetroot Hummus Bowl', 285, _IMG_BOWL, ['happy', 'neutral'], 'Vibrant color', 'Ruby beetroot hummus with warm pita and crunchy roasted veggies.', 'Bright nitrates support healthy blood flow and mental clarity.'),

    # --- Noodles, Ramen & Asian Comfort (14) ---
    ('Miso & Ginger Ramen', 360, _IMG_RAMEN, ['sad', 'crying', 'exhausted', 'relaxed'], 'Steady warmth', 'Warm fermented broth and ginger ease tension without feeling heavy.', 'Warm miso supports gut-brain serotonin while ginger calms tension.'),
    ('Spicy Chili Ramen', 370, _IMG_RAMEN, ['exhausted', 'happy'], 'Warm spark', 'Hearty noodle soup simmered in aromatic chili-garlic broth.', 'Capsaicin triggers gentle endorphin release to boost alertness.'),
    ('Veg Hakka Noodles', 230, _IMG_RAMEN, ['happy', 'neutral'], 'Wok energy', 'Stir-fried noodles tossed with crunchy cabbage, carrots, and soy.', 'Savory wok-tossed veggies make an upbeat, satisfying meal.'),
    ('Chicken Schezwan Noodles', 265, _IMG_RAMEN, ['happy', 'exhausted'], 'Bold kick', 'Fiery wok-tossed noodles with tender chicken and spring onions.', 'Bold spices shake off low energy and add instant cheer.'),
    ('Veg Manchurian & Fried Rice', 255, _IMG_RAMEN, ['happy', 'sad'], 'Crispy comfort', 'Golden veggie dumplings in tangy soy-garlic sauce with rice.', 'Classic Indo-Chinese comfort brings instant nostalgic smiles.'),
    ('Pad Thai Veg', 310, _IMG_RAMEN, ['happy', 'neutral', 'relaxed'], 'Nutty zing', 'Rice noodles with tofu, bean sprouts, lime, and crushed peanuts.', 'Sweet-sour lime and nutty protein lift mood harmoniously.'),
    ('Thai Green Curry & Rice', 335, _IMG_BOWL, ['relaxed', 'exhausted'], 'Aromatic calm', 'Creamy coconut herb curry infused with lemongrass and basil.', 'Fragrant lemongrass soothes the senses and comforts warmly.'),
    ('Thai Red Curry & Rice', 340, _IMG_RAMEN, ['exhausted', 'happy'], 'Warm depth', 'Rich coconut curry with roasted red chilies and jasmine rice.', 'Warming spices boost energy gently without heaviness.'),
    ('Veg Momos with Red Chutney', 175, _IMG_COMFORT, ['happy', 'sad', 'relaxed'], 'Steamed joy', 'Soft steamed dumplings served hot with smoky tomato chili dip.', 'Warm bite-sized comfort is perfect for relaxing or cheering up.'),
    ('Chicken Momos (Steamed)', 205, _IMG_COMFORT, ['happy', 'exhausted'], 'Hot bites', 'Juicy steamed dumplings paired with spicy garlic chutney.', 'Warm savory protein refuels quickly after a long day.'),
    ('Japanese Katsu Curry', 360, _IMG_COMFORT, ['sad', 'crying', 'happy'], 'Rich hug', 'Crispy cutlet paired with mild, velvety golden curry over rice.', 'Mildly sweet warm curry comforts deeply on hard days.'),
    ('Korean Kimchi Fried Rice', 295, _IMG_RAMEN, ['neutral', 'exhausted'], 'Probiotic zing', 'Tangy fermented kimchi tossed with rice, veggies, and sesame.', 'Fermented kimchi supports gut microbes linked to brighter moods.'),
    ('Veg Thukpa', 235, _IMG_RAMEN, ['sad', 'crying', 'exhausted', 'relaxed'], 'Mountain warmth', 'Himalayan clear noodle soup brimming with fresh greens and herbs.', 'Hydrating ginger-herb broth gently warms and restores calm.'),
    ('Gobi Manchurian Dry', 210, _IMG_RAMEN, ['happy', 'relaxed'], 'Crispy fun', 'Bengaluru cafe favorite—crispy cauliflower in glossy garlic glaze.', 'Playful crunchy texture pairs effortlessly with happy moods.'),

    # --- Pasta, Burgers, Pizza & Cafe Comfort (16) ---
    ('Creamy Mac & Cheese', 280, _IMG_COMFORT, ['sad', 'crying', 'relaxed'], 'Gentle comfort', 'Rich, warm comfort food crafted to soothe tough, emotional moments.', 'Warm carbs trigger serotonin release for soothing emotional lift.'),
    ('Truffle Mushroom Pasta', 340, _IMG_COMFORT, ['relaxed', 'sad', 'crying'], 'Velvet calm', 'Creamy penne tossed with earthy mushrooms and aromatic truffle oil.', 'Earthy mushrooms provide vitamin D and calming comfort.'),
    ('Penne Arrabbiata', 275, _IMG_RAMEN, ['happy', 'neutral'], 'Zesty spark', 'Al dente pasta in garlicky, spiced crushed tomato sauce.', 'Garlic and light spice boost circulation and brighten mood.'),
    ('Pesto Basil Pasta', 300, _IMG_BOWL, ['relaxed', 'neutral', 'happy'], 'Herbal fresh', 'Pasta coated in fresh basil, pine nuts, olive oil, and parmesan.', 'Fresh basil aroma gently relaxes mind and body.'),
    ('Classic Margherita Pizza', 295, _IMG_COMFORT, ['happy', 'relaxed', 'neutral'], 'Simple joy', 'Wood-fired crust topped with tomato sauce, mozzarella, and basil.', 'Familiar warm flavors deliver easy happiness anytime.'),
    ('Farmhouse Veggie Pizza', 330, _IMG_COMFORT, ['happy', 'neutral'], 'Colorful slice', 'Crisp crust loaded with bell peppers, olives, corn, and cheese.', 'Vibrant veggies add crunch and uplifting antioxidants.'),
    ('Crispy Paneer Burger', 235, _IMG_COMFORT, ['happy', 'exhausted'], 'Hearty crunch', 'Spiced crispy paneer patty with lettuce, tomato, and house mayo.', 'Filling protein-carb combo restores low energy quickly.'),
    ('Classic Truffles Veg Burger', 240, _IMG_COMFORT, ['happy', 'sad'], 'Iconic bite', 'Bengaluru favorite burger packed with melted cheese and crisp patty.', 'Nostalgic indulgent comfort lifts spirits effortlessly.'),
    ('Peri Peri French Fries', 165, _IMG_COMFORT, ['happy', 'sad', 'relaxed'], 'Warm crunch', 'Golden crisp fries dusted with zesty peri-peri seasoning.', 'Warm crunchy comfort food sparks quick smiles.'),
    ('Cheese Garlic Bread', 180, _IMG_COMFORT, ['sad', 'crying', 'relaxed', 'happy'], 'Toasty hug', 'Warm toasted baguette smothered in garlic butter and melted cheese.', 'Aromatic garlic butter warmth immediately eases stress.'),
    ('Grilled Veg Sandwich', 175, _IMG_COMFORT, ['neutral', 'exhausted'], 'Easy lunch', 'Toasted bread layered with mint chutney, cucumber, potato, and cheese.', 'Light familiar warmth fuels busy days smoothly.'),
    ('Mushroom Melt Toast', 220, _IMG_COMFORT, ['relaxed', 'sad'], 'Savory cozy', 'Garlic-sauteed mushrooms baked under bubbling cheese on sourdough.', 'Warm umami richness feels deeply grounding and cozy.'),
    ('Classic Veg Lasagna', 350, _IMG_COMFORT, ['sad', 'crying', 'relaxed'], 'Baked warmth', 'Layered pasta sheets with rich tomato sauce, veggies, and cheese.', 'Slow-baked layered comfort is ideal for unwinding.'),
    ('White Sauce Alfredo Pasta', 295, _IMG_COMFORT, ['sad', 'crying', 'relaxed'], 'Silky soothe', 'Creamy parmesan sauce hugging warm fettuccine and broccoli.', 'Smooth, mild richness gently relaxes anxious minds.'),
    ('Loaded Nachos Bowl', 250, _IMG_COMFORT, ['happy', 'relaxed'], 'Shareable fun', 'Tortilla chips topped with warm cheese, salsa, beans, and jalapenos.', 'Fun crunchy bites bring upbeat social energy.'),
    ('Club Veg Sandwich', 210, _IMG_COMFORT, ['neutral', 'exhausted'], 'Classic fuel', 'Triple-decker toasted sandwich with fresh veggies and creamy spread.', 'Balanced crunch and carbs banish mid-day fatigue.'),

    # --- Desserts & Sweet Comfort (10) ---
    ('Chocolate Lava Cake', 220, _IMG_DESSERT, ['sad', 'crying', 'happy'], 'Sweet comfort', 'Warm dark chocolate with a molten center to bring gentle comfort.', 'Cocoa flavonoids trigger endorphins and soothe stress gently.'),
    ('Death by Chocolate (DBC)', 240, _IMG_DESSERT, ['sad', 'crying', 'happy'], 'Bengaluru icon', 'Rich chocolate cake, vanilla ice cream, hot fudge, and nuts.', 'Iconic warm-cold indulgence sparks instant joy.'),
    ('Dark Chocolate Brownie', 180, _IMG_DESSERT, ['sad', 'crying', 'exhausted', 'relaxed'], 'Cocoa lift', 'Fudgy 70% dark chocolate brownie topped with roasted walnuts.', 'Magnesium and cocoa lift low mood gently.'),
    ('Gulab Jamun (Warm)', 130, _IMG_DESSERT, ['sad', 'crying', 'happy', 'relaxed'], 'Festive warmth', 'Soft milk dumplings soaked in warm cardamom-rose syrup.', 'Rose and cardamom aromas calm emotions naturally.'),
    ('Gajar Ka Halwa', 165, _IMG_DESSERT, ['sad', 'crying', 'relaxed'], 'Winter hug', 'Slow-simmered sweet carrot pudding with ghee and roasted cashews.', 'Warm spices and comforting sweetness soothe tough days.'),
    ('Tiramisu Cup', 260, _IMG_DESSERT, ['exhausted', 'happy', 'relaxed'], 'Coffee velvet', 'Espresso-soaked layers with velvety mascarpone and cocoa dusting.', 'Gentle caffeine and cocoa boost alertness warmly.'),
    ('Vanilla Bean Ice Cream', 145, _IMG_DESSERT, ['sad', 'crying', 'happy', 'relaxed'], 'Classic cool', 'Creamy scoop infused with real Madagascar vanilla bean.', 'Sweet vanilla aroma evokes calm, happy memories.'),
    ('Belgian Chocolate Waffle', 210, _IMG_DESSERT, ['happy', 'sad', 'crying'], 'Crispy sweet', 'Warm golden waffle drizzled generously with silky melted chocolate.', 'Warm crisp sweetness provides quick cheering comfort.'),
    ('Red Velvet Cupcake', 140, _IMG_DESSERT, ['happy', 'relaxed'], 'Soft cheer', 'Tender cocoa sponge crowned with tangy cream cheese frosting.', 'Delightful light treat matches celebratory moments.'),
    ('Rasmalai (2 pcs)', 155, _IMG_DESSERT, ['relaxed', 'happy', 'sad'], 'Saffron calm', 'Soft paneer discs steeped in chilled saffron-pistachio milk.', 'Saffron and cooling milk gently soothe emotional fatigue.'),

    # --- Beverages & Smoothies (10) ---
    ('Tropical Smoothie', 190, _IMG_SMOOTHIE, ['happy', 'exhausted', 'neutral'], 'Bright lift', 'Chilled mango, pineapple, and coconut water for a quick lift.', 'Vitamin C and coconut hydration fight sluggishness quickly.'),
    ('Mango Lassi', 145, _IMG_SMOOTHIE, ['happy', 'relaxed', 'exhausted'], 'Sunny sip', 'Thick probiotic yogurt blended with sweet Alphonso mango.', 'Probiotics and sweet mango nourish gut-brain happiness.'),
    ('South Indian Filter Coffee', 95, _IMG_SMOOTHIE, ['exhausted', 'neutral', 'happy'], 'Morning wake', 'Traditional frothy brass-tumbler kaapi brewed fresh with chicory.', 'Smooth caffeine aroma restores crisp morning alertness.'),
    ('Masala Chai', 75, _IMG_SMOOTHIE, ['sad', 'crying', 'exhausted', 'relaxed'], 'Soulful sip', 'Warm spiced black tea simmered with ginger, cardamom, and milk.', 'Ginger and cardamom tea immediately calms and comforts.'),
    ('Chamomile Herbal Tea', 130, _IMG_SMOOTHIE, ['relaxed', 'sad', 'crying'], 'Deep calm', 'Caffeine-free golden floral infusion for peaceful unwinding.', 'Chamomile naturally eases nervous tension and anxiety.'),
    ('Green Detox Smoothie', 210, _IMG_SMOOTHIE, ['exhausted', 'neutral'], 'Clean spark', 'Spinach, green apple, cucumber, and mint blended ice cold.', 'Iron-rich greens and mint refresh mental focus cleanly.'),
    ('Cold Coffee with Ice Cream', 175, _IMG_SMOOTHIE, ['happy', 'exhausted'], 'Cool boost', 'Creamy chilled coffee blended thick with vanilla ice cream.', 'Refreshing caffeine pick-me-up brightens tired afternoons.'),
    ('Fresh Lime Soda (Sweet-Salt)', 90, _IMG_SMOOTHIE, ['exhausted', 'neutral', 'happy'], 'Hydrate fast', 'Sparkling citrus cooler with a pinch of salt for instant balance.', 'Electrolytes and citrus instantly revive drained energy.'),
    ('Hot Chocolate with Marshmallows', 185, _IMG_DESSERT, ['sad', 'crying', 'relaxed'], 'Cozy mug', 'Velvety warm dark cocoa poured thick into a comforting mug.', 'Warm cocoa relaxes muscles and wraps tough days in comfort.'),
    ('Strawberry Banana Smoothie', 195, _IMG_SMOOTHIE, ['happy', 'exhausted', 'relaxed'], 'Berry glow', 'Creamy blend of sweet strawberries, ripe banana, and milk.', 'Natural B6 and berries gently elevate mood and stamina.'),
]


def get_all_dishes():
    import json
    import os

    pool = []
    pool_path = os.path.join(os.path.dirname(__file__), 'static', 'dish_image_pool.json')
    if os.path.exists(pool_path):
        try:
            with open(pool_path, 'r', encoding='utf-8-sig') as f:
                pool = json.load(f)
        except Exception:
            pool = []

    # Category start offsets matching the 7 Unsplash search batches (30 photos each)
    # 0..19: South Indian (batch 0 @ 0)
    # 20..39: North Indian (batch 1 @ 30)
    # 40..57: Bowls & Healthy (batch 2 @ 60)
    # 58..71: Noodles & Asian (batch 3 @ 90)
    # 72..87: Pasta/Pizza/Cafe (batch 4 @ 120)
    # 88..97: Desserts (batch 5 @ 150)
    # 98..107: Beverages (batch 6 @ 180)
    def pick_unique_image(idx, fallback_img):
        if len(pool) < 210:
            return fallback_img
        if idx < 20:
            return pool[idx]
        if idx < 40:
            return pool[30 + (idx - 20)]
        if idx < 58:
            return pool[60 + (idx - 40)]
        if idx < 72:
            return pool[90 + (idx - 58)]
        if idx < 88:
            return pool[120 + (idx - 72)]
        if idx < 98:
            return pool[150 + (idx - 88)]
        return pool[180 + (idx - 98)]

    catalog = []
    for idx, (name, price, img, moods, tag, desc, why_good) in enumerate(_RAW_DISHES):
        hotel_name, dist, eta = _HOTELS[idx % len(_HOTELS)]
        slug = name.lower().replace('&', 'and').replace('(', '').replace(')', '').replace("'", '').replace(' ', '-')
        unique_img = pick_unique_image(idx, img)
        catalog.append({
            'slug': slug,
            'name': name,
            'restaurant': hotel_name,
            'distance': dist,
            'eta': eta,
            'price': price,
            'description': desc,
            'why_good': why_good,
            'short_desc': desc,
            'tag': tag,
            'kitchens_count': len(_HOTELS),
            'image': unique_img,
            'alt': name,
            'moods': moods,
        })
    return catalog
