# dishes_data.py
"""Curated MoodMeal catalog containing the exact mood-matched Indian & comfort dishes."""
import json
import os

_FALLBACK_IMG = '/static/image/food/healthy_bowl.jpg'

_HOTELS = [
    ('MTR — Lalbagh Road', '1.8 km', '20–25 min'),
    ('Truffles — Indiranagar', '2.4 km', '22–28 min'),
    ('Meghana Foods — Koramangala', '3.1 km', '25–30 min'),
    ('Sante Spa Cuisine — Indiranagar', '2.1 km', '22–26 min'),
    ('Vidyarthi Bhavan — Basavanagudi', '2.9 km', '25–32 min'),
]

# Exact ordered dish list per mood
MOOD_DISH_ORDER = {
    'happy': [
        'Pani Puri',
        'Masala Dosa',
        'Pav Bhaji',
        'Chicken Biryani',
        'Paneer Tikka',
        'Pizza',
        'Chocolate Cake',
        'Gulab Jamun',
        'Ice Cream',
        'Jalebi',
        'Momos',
        'Samosa',
        'Chole Bhature',
        'Mango Shake',
        'Chocolate Brownie',
    ],
    'sad': [
        'Chocolate',
        'Ice Cream',
        'Maggi Noodles',
        'Curd Rice',
        'Dal Khichdi',
        'Hot Chocolate',
        'Gulab Jamun',
        'Masala Dosa',
        'Tomato Soup',
        'French Fries',
        'Bread Jam',
        'Paneer Butter Masala',
        'Veg Pulao',
        'Rasmalai',
        'Aloo Paratha with Curd',
    ],
    'exhausted': [
        'Burger',
        'Banana Milkshake',
        'ABC Juice',
        'Bread Omelet',
        'Egg Dosa',
        'Chicken Biryani',
        'Lemon Juice',
        'Curd Rice',
        'Idli with Sambar',
        'Poha',
        'Upma',
        'Peanut Butter Sandwich',
        'Oats with Milk and Bananas',
        'Sweet Lassi',
        'Coconut Water',
    ],
    'relaxed': [
        'Idli with Sambar',
        'Curd Rice',
        'Vegetable Pulao',
        'Masala Chai with Biscuits',
        'Rava Dosa',
        'Pongal',
        'Fruit Salad',
        'Sweet Corn',
        'Roasted Peanuts',
        'Murukku',
        'Aloo Paratha',
        'Paneer Sandwich',
        'Coconut Rice',
        'Payasam',
        'Fresh Fruit Juice',
    ],
    'crying': [
        'Chocolate Ice Cream',
        'Maggi Noodles',
        'Hot Tea',
        'Pakora',
        'French Fries',
        'Cheese Sandwich',
        'Gulab Jamun',
        'Masala Dosa',
        'Hot Chocolate',
        'Chicken Soup',
        'Curd Rice',
        'Aloo Paratha',
        'Bread Omelet',
        'Chocolate Cake',
    ],
    'neutral': [
        'Rice and Dal',
        'Chapati with Sabzi',
        'Idli with Chutney',
        'Plain Dosa',
        'Veg Pulao',
        'Lemon Rice',
        'Curd Rice',
        'Vegetable Upma',
        'Poha',
        'Ragi Dosa',
        'Sambar Rice',
        'Tomato Rice',
        'Chapati with Paneer Curry',
        'Rice with Rasam',
    ],
}

# Build reverse lookup: dish_name -> list of moods (preserving MOOD_DISH_ORDER keys)
_DISH_MOODS = {}
for _mood_key, _names in MOOD_DISH_ORDER.items():
    for _name in _names:
        _DISH_MOODS.setdefault(_name, [])
        if _mood_key not in _DISH_MOODS[_name]:
            _DISH_MOODS[_name].append(_mood_key)

# (name, price_inr, tag, desc, why_good)
_DISH_META = {
    'Pani Puri': (90, 'Tangy burst', 'Crisp hollow puris filled with spiced potato, chickpeas, and chilled mint-tamarind water.', 'Zesty mint and crunchy bites trigger instant excitement and playful energy.'),
    'Masala Dosa': (140, 'Crispy classic', 'Golden fermented crepe stuffed with spiced potato palya, chutney, and warm sambar.', 'Fermented rice-lentil batter supports gut health and steady feel-good energy.'),
    'Pav Bhaji': (150, 'Street feast', 'Buttery spiced vegetable mash served hot with toasted pav buns, onion, and lime.', 'Warm aromatic spices and soft toasted pav make celebratory moments extra joyful.'),
    'Chicken Biryani': (290, 'Royal energy', 'Fragrant slow-cooked basmati rice layered with spiced chicken, saffron, and raita.', 'Protein-rich chicken and saffron rice refuel stamina and elevate upbeat moods.'),
    'Paneer Tikka': (260, 'Smoky zest', 'Char-grilled spiced paneer cubes served sizzling with mint-coriander chutney.', 'High-protein char-grilled bites keep energy bright without feeling heavy.'),
    'Pizza': (295, 'Shareable joy', 'Oven-baked crust topped with tangy tomato sauce, melted mozzarella, and herbs.', 'Warm cheese and familiar savory flavors spark effortless happiness.'),
    'Chocolate Cake': (210, 'Sweet cheer', 'Soft layered chocolate sponge coated in silky dark cocoa ganache.', 'Cocoa flavonoids release endorphins that heighten joyful feelings.'),
    'Gulab Jamun': (120, 'Festive warmth', 'Soft milk-solid dumplings soaked in warm cardamom and rose sugar syrup.', 'Rose and cardamom aromas evoke nostalgia and comforting warmth.'),
    'Ice Cream': (130, 'Cool delight', 'Creamy chilled scoops made with rich milk and classic sweet flavor.', 'Cool creamy sweetness evokes happy memories and lifts spirits fast.'),
    'Jalebi': (110, 'Golden swirl', 'Crisp saffron-kissed fried spirals steeped in warm sugary syrup.', 'Warm crunchy sweetness brings bright festive cheer in every bite.'),
    'Momos': (160, 'Hot bites', 'Soft steamed dumplings served fresh with spicy red tomato-garlic chutney.', 'Warm bite-sized comfort is ideal for happy snacking and sharing.'),
    'Samosa': (80, 'Crispy snack', 'Golden flaky pastry stuffed with spiced potatoes and peas, served with chutneys.', 'Crunchy spiced comfort pairs effortlessly with upbeat tea-time vibes.'),
    'Chole Bhature': (210, 'Hearty joy', 'Rich spiced chickpea curry paired with fluffy golden fried bhature.', 'Chickpeas supply tryptophan that supports natural serotonin balance.'),
    'Mango Shake': (140, 'Sunny sip', 'Thick chilled mango milkshake blended creamy and naturally sweet.', 'Vitamin-rich ripe mango adds sunshine sweetness to happy moments.'),
    'Chocolate Brownie': (175, 'Fudgy treat', 'Warm dense dark chocolate brownie with a soft gooey center.', 'Magnesium-rich cocoa provides a smooth, uplifting mood boost.'),
    'Chocolate': (110, 'Quick comfort', 'Smooth rich chocolate squares crafted to melt gently on the palate.', 'Cocoa encourages serotonin and endorphin release for gentle comfort.'),
    'Maggi Noodles': (95, 'Cozy bowl', 'Hot masala-spiced instant noodles cooked comforting and piping hot.', 'Nostalgic warm masala noodles soothe stressed and low evenings quickly.'),
    'Curd Rice': (125, 'Cooling calm', 'Tempered yogurt rice finished with mustard seeds, ginger, and curry leaves.', 'Probiotic curd calms the gut-brain axis and steadies emotions gently.'),
    'Dal Khichdi': (185, 'Deep comfort', 'Soft yellow lentil and rice porridge finished with warm ghee and mild spices.', 'Easy-to-digest warm protein wraps tough days in soothing calm.'),
    'Hot Chocolate': (165, 'Cozy mug', 'Velvety thick dark cocoa served steaming hot in a comforting cup.', 'Warm milk and cocoa relax tense shoulders and brighten heavy moods.'),
    'Tomato Soup': (145, 'Warm soothe', 'Slow-simmered ripe tomato soup accented with black pepper and herbs.', 'Lycopene-rich warm broth gently comforts and hydrates.'),
    'French Fries': (135, 'Warm crunch', 'Golden crispy potato fries lightly tossed with sea salt.', 'Simple warm crunch sparks quick comfort and easy smiles.'),
    'Bread Jam': (75, 'Sweet simple', 'Soft toasted bread generously layered with sweet fruity jam.', 'Nostalgic childhood sweetness offers gentle, effortless reassurance.'),
    'Paneer Butter Masala': (275, 'Creamy comfort', 'Soft cottage cheese simmered in buttery tomato-cashew masala gravy.', 'Rich smooth gravy and warm spices deliver deeply soothing satisfaction.'),
    'Veg Pulao': (195, 'Light fragrance', 'Basmati rice gently cooked with green peas, carrots, and whole spices.', 'Balanced, mildly spiced rice keeps digestion calm and moods steady.'),
    'Rasmalai': (150, 'Saffron calm', 'Soft paneer discs steeped in chilled saffron and pistachio milk.', 'Saffron and soothing milk gently comfort emotional fatigue.'),
    'Aloo Paratha with Curd': (165, 'Home hug', 'Whole-wheat flatbread stuffed with spiced potato, served with cool curd.', 'Warm homestyle carbs paired with probiotic curd bring grounding comfort.'),
    'Burger': (185, 'Hearty fuel', 'Juicy freshly grilled burger layered with crisp veggies, melted cheese, and toasted bun.', 'Filling protein and warm carbs restore low energy quickly when feeling drained.'),
    'Banana Milkshake': (130, 'Creamy boost', 'Chilled blend of ripe bananas, milk, and a touch of natural sweetness.', 'Gentle carbs and protein help bounce back from physical tiredness.'),
    'ABC Juice': (145, 'Vitality sip', 'Fresh cold-pressed apple, beetroot, and carrot juice.', 'Iron- and antioxidant-rich juice restores stamina naturally.'),
    'Bread Omelet': (120, 'Protein toast', 'Fluffy spiced egg omelet folded with toasted golden bread slices.', 'Quick protein and energy revive exhausted bodies without heaviness.'),
    'Egg Dosa': (150, 'Power crisp', 'Crisp dosa layered with seasoned egg, pepper, and fresh coriander.', 'Balanced fermented carbs and egg protein recharge low stamina.'),
    'Lemon Juice': (65, 'Fresh spark', 'Chilled freshly squeezed lemon cooler lightly sweetened for balance.', 'Vitamin C and hydration instantly refresh a tired mind.'),
    'Idli with Sambar': (110, 'Steamed fuel', 'Soft steamed rice cakes served with warm lentil-vegetable sambar.', 'Light steamed carbs and lentils rebuild energy gently.'),
    'Poha': (100, 'Light start', 'Flattened rice tossed with turmeric, mustard seeds, onions, and peanuts.', 'Iron-rich poha restores mid-day energy without sluggishness.'),
    'Upma': (105, 'Warm simple', 'Savory roasted semolina cooked with ginger, curry leaves, and mustard seeds.', 'Quick, gentle carbohydrates fuel tired afternoons smoothly.'),
    'Peanut Butter Sandwich': (115, 'Steady fuel', 'Soft toasted bread spread generously with creamy roasted peanut butter.', 'Healthy fats and plant protein fight fatigue and keep you full.'),
    'Oats with Milk and Bananas': (135, 'Calm energy', 'Warm creamy oats simmered in milk and topped with ripe banana slices.', 'Slow-release complex carbs replenish stamina steadily.'),
    'Sweet Lassi': (110, 'Cool recharge', 'Thick frothy yogurt drink blended sweet and lightly spiced with cardamom.', 'Probiotics and natural sugars cool and re-energize tired days.'),
    'Coconut Water': (75, 'Pure hydrate', 'Refreshing chilled tender coconut water packed with electrolytes.', 'Natural potassium and electrolytes revive exhaustion quickly.'),
    'Vegetable Pulao': (200, 'Easy aroma', 'Fragrant rice steamed with colorful garden vegetables and gentle spices.', 'Light wholesome meal supports calm, relaxed dining.'),
    'Masala Chai with Biscuits': (85, 'Evening unwind', 'Hot spiced ginger-cardamom tea paired with crisp tea-time biscuits.', 'Warm spiced chai slows the pace and invites quiet relaxation.'),
    'Rava Dosa': (145, 'Light crunch', 'Lacy crisp semolina crepe studded with cumin, pepper, and green chilies.', 'Warm spices keep digestion light while unwinding.'),
    'Pongal': (135, 'Gentle warmth', 'Slow-cooked rice and moong dal tempered with ghee, pepper, and cashews.', 'Soothing warm textures ease tension and restore calm.'),
    'Fruit Salad': (130, 'Bright fresh', 'Chilled bowl of fresh seasonal fruits tossed light and juicy.', 'Vitamins and natural hydration keep relaxed moments refreshing.'),
    'Sweet Corn': (95, 'Warm snack', 'Steamed golden sweet corn tossed lightly with butter and mild spice.', 'Light sweet crunch makes an easy, calming snack.'),
    'Roasted Peanuts': (70, 'Crunchy bite', 'Warm roasted peanuts tossed with a light pinch of salt.', 'Healthy fats and magnesium help calm tired nerves.'),
    'Murukku': (80, 'Savory swirl', 'Classic crispy South Indian spiral rice-flour snack.', 'Light crunchy bites pair perfectly with relaxed tea time.'),
    'Aloo Paratha': (145, 'Warm classic', 'Golden whole-wheat flatbread stuffed with mildly spiced mashed potato.', 'Simple homestyle warmth grounds both relaxed and tough days.'),
    'Paneer Sandwich': (155, 'Toasty bite', 'Grilled sandwich filled with seasoned paneer, herbs, and fresh veggies.', 'Balanced protein and warm crunch keep relaxed evenings satisfying.'),
    'Coconut Rice': (140, 'Coastal calm', 'Steamed rice tossed with fresh grated coconut, mustard seeds, and cashews.', 'Gentle coconut fats soothe inflammation and promote ease.'),
    'Payasam': (135, 'Sweet peace', 'Traditional slow-simmered milk dessert with cardamom and roasted cashews.', 'Warm aromatic sweetness offers peaceful comfort after long days.'),
    'Fresh Fruit Juice': (115, 'Pure refresh', 'Freshly pressed seasonal fruit juice served chilled.', 'Natural antioxidants hydrate and refresh gently.'),
    'Chocolate Ice Cream': (140, 'Cool soothe', 'Rich velvety chocolate ice cream served chilled and creamy.', 'Cold cocoa sweetness gently eases emotional overwhelm.'),
    'Hot Tea': (65, 'Warm sip', 'Soothing steaming cup of freshly brewed comforting tea.', 'A warm cup slows breathing and brings immediate quiet comfort.'),
    'Pakora': (105, 'Rainy crisp', 'Hot crispy gram-flour fritters spiced lightly with onion and ginger.', 'Warm crunchy comfort is deeply soothing on tearful or gloomy days.'),
    'Cheese Sandwich': (135, 'Melty hug', 'Toasted bread loaded with warm gooey melted cheese.', 'Mild, creamy warmth feels gentle and reassuring when upset.'),
    'Chicken Soup': (185, 'Gentle heal', 'Clear warming chicken broth simmered with soft herbs and black pepper.', 'Hydrating warm broth nourishes and comforts fragile moments.'),
    'Rice and Dal': (160, 'Daily balance', 'Steamed white rice paired with comforting tempered yellow dal.', 'Classic simple protein-carb balance keeps moods even and steady.'),
    'Chapati with Sabzi': (165, 'Home plate', 'Soft whole-wheat chapatis served with seasonal home-style vegetable sabzi.', 'Wholesome everyday fibers maintain steady focus and energy.'),
    'Idli with Chutney': (95, 'Light calm', 'Soft steamed idlis paired with fresh coconut and tomato chutneys.', 'Easy-to-digest breakfast keeps mornings clear and neutral.'),
    'Plain Dosa': (105, 'Simple crisp', 'Thin golden crisp dosa served with classic chutneys.', 'Light fermented crepe nourishes cleanly without heaviness.'),
    'Lemon Rice': (120, 'Zesty light', 'Turmeric-tinted rice brightened with fresh lemon juice and peanuts.', 'Crisp citrus aroma keeps minds fresh and evenly focused.'),
    'Vegetable Upma': (115, 'Balanced start', 'Soft semolina upma cooked with tender peas, carrots, and herbs.', 'Gentle steady carbs support smooth everyday energy.'),
    'Ragi Dosa': (135, 'Millet crisp', 'Nutritious finger-millet dosa served crisp with fresh chutney.', 'Calcium- and iron-rich ragi supports steady focus all day.'),
    'Sambar Rice': (145, 'One-pot meal', 'Warm rice simmered with tangy lentil sambar and seasonal veggies.', 'Well-rounded homestyle bowl keeps energy grounded and calm.'),
    'Tomato Rice': (135, 'Mildly spiced', 'Fragrant rice cooked with ripe tomatoes, curry leaves, and whole spices.', 'Balanced tangy warmth makes an easy everyday lunch.'),
    'Chapati with Paneer Curry': (220, 'Steady protein', 'Soft whole-wheat chapatis paired with mild flavorful paneer curry.', 'Steady protein and whole grains sustain even mental focus.'),
    'Rice with Rasam': (135, 'Soothing light', 'Steamed rice served with warm peppery-tamarind South Indian rasam.', 'Light aromatic broth supports digestion and quiet clarity.'),
}


def _load_image_map():
    img_path = os.path.join(os.path.dirname(__file__), 'static', 'dish_images.json')
    if os.path.exists(img_path):
        try:
            with open(img_path, 'r', encoding='utf-8-sig') as f:
                raw = json.load(f)
            return {
                name: (entry['url'] if isinstance(entry, dict) else entry)
                for name, entry in raw.items()
                if (isinstance(entry, dict) and entry.get('url')) or isinstance(entry, str)
            }
        except Exception:
            return {}
    return {}


def get_all_dishes():
    image_map = _load_image_map()
    catalog = []
    for idx, (name, (price, tag, desc, why_good)) in enumerate(_DISH_META.items()):
        hotel_name, dist, eta = _HOTELS[idx % len(_HOTELS)]
        slug = (
            name.lower()
            .replace('&', 'and')
            .replace('(', '')
            .replace(')', '')
            .replace("'", '')
            .replace(' ', '-')
        )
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
            'image': image_map.get(name, _FALLBACK_IMG),
            'alt': name,
            'moods': _DISH_MOODS.get(name, ['neutral']),
        })
    return catalog
