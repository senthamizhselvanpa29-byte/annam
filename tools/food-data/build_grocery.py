"""Grocery list data for Annam's diet plan.

For every dish the diet planner can pick, work out the raw ingredients to buy per 100 g of the cooked dish.
- Annam's own recipe dishes (AN_*): their recipe in build_ifct.py, cooked weight = raw total x yield (+ frying oil).
- Other dishes: a typical home recipe (written here) or the INDB recipe's ingredient list. The cooked weight is set so the
  recipe's calories match the calories the app shows for that dish, so the shopping amounts agree with the plan.
- Single foods (milk, curd, fruit, nuts, eggs, paneer, bread): bought as they are.
Output: grocery.js with GITEMS (item names in English / Tamil / Hindi, shop group, grams per piece) and GDISH.
Paste it into index.html in place of the two lines after "/* grocery data, made by tools/food-data/build_grocery.py */".

Run it in the folder where build_ifct.py wrote ifct_raw.json. dish_kcal.json (next to this file) holds the calories per 100 g
that the app shows for every dish the diet planner can pick (the COMBOS items, read from the app's FOOD table).
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

def load():
    """Annam's own recipe dishes (DISHES in build_ifct.py), by id."""
    s = open(os.path.join(HERE, "build_ifct.py"), encoding="utf-8").read()
    a = s.index("B = [['small bowl'"); b = s.index("dishes = []")
    ns = {}
    exec(s[a:b], ns)
    return {d[0]: d for d in ns["DISHES"]}

RAW = {x['id'][2:]: x for x in json.load(open("ifct_raw.json", encoding="utf-8"))}
KCAL = json.load(open(os.path.join(HERE, "dish_kcal.json"), encoding="utf-8"))
AN = load()

# kcal per 100 g for codes that IFCT 2017 does not list
EXTRA_KCAL = {'SALT': 0, 'SUGAR': 398, 'CURD': 60, 'BUTTER': 729, 'CREAM': 250, 'WATER': 0, 'COFFEE': 2,
              'BESAN': 329, 'ROASTGRAM': 329, 'OATS': 374, 'BREAD': 247, 'TEA': 0, 'COFFEE_P': 0, 'MIXVEG': 29, 'GARAM': 0}
def kc(code):
    return EXTRA_KCAL[code] if code in EXTRA_KCAL else RAW[code]['v'][0]

# shop groups: grain, dal, veg, fruit, dairy, meat, oil, pantry, spice
# id: (English, Tamil, Hindi, group, grams per piece when counted, 0 = by weight; -1 = by volume)
ITEMS = {
 'rice': ("Rice", "அரிசி (பச்சரிசி)", "चावल", 'grain', 0),
 'idli_rice': ("Idli rice / boiled rice", "இட்லி அரிசி / புழுங்கல் அரிசி", "इडली चावल / उबला चावल", 'grain', 0),
 'red_rice': ("Brown or red rice", "கைக்குத்தல் / சிவப்பு அரிசி", "ब्राउन या लाल चावल", 'grain', 0),
 'atta': ("Wheat flour (atta)", "கோதுமை மாவு", "गेहूं का आटा", 'grain', 0),
 'maida': ("Maida", "மைதா", "मैदा", 'grain', 0),
 'rava': ("Rava (semolina)", "ரவை", "सूजी (रवा)", 'grain', 0),
 'samba_rava': ("Samba wheat rava (broken wheat)", "சம்பா கோதுமை ரவை", "दलिया", 'grain', 0),
 'semiya': ("Vermicelli", "சேமியா", "सेवइयाँ", 'grain', 0),
 'ragi': ("Ragi flour", "கேழ்வரகு மாவு", "रागी आटा", 'grain', 0),
 'kambu': ("Kambu (bajra)", "கம்பு", "बाजरा", 'grain', 0),
 'samai': ("Samai (little millet)", "சாமை", "कुटकी (सामा)", 'grain', 0),
 'varagu': ("Varagu (kodo millet)", "வரகு", "कोदो", 'grain', 0),
 'poha': ("Poha / aval", "அவல்", "पोहा", 'grain', 0),
 'oats': ("Rolled oats", "ஓட்ஸ்", "ओट्स", 'grain', 0),
 'bread': ("Whole wheat bread (slices)", "கோதுமை பிரெட் (துண்டுகள்)", "आटा ब्रेड (स्लाइस)", 'grain', 30),
 'toor': ("Toor dal", "துவரம் பருப்பு", "अरहर (तूर) दाल", 'dal', 0),
 'moong': ("Moong dal (yellow)", "பாசிப் பருப்பு", "मूंग दाल (धुली)", 'dal', 0),
 'urad': ("Urad dal", "உளுத்தம் பருப்பு", "उड़द दाल", 'dal', 0),
 'chana_dal': ("Chana dal", "கடலைப் பருப்பு", "चना दाल", 'dal', 0),
 'pottukadalai': ("Roasted gram (pottukadalai)", "பொட்டுக்கடலை", "भुना चना (दालिया)", 'dal', 0),
 'besan': ("Gram flour (besan)", "கடலை மாவு", "बेसन", 'dal', 0),
 'chickpeas': ("Chickpeas (chana)", "கொண்டைக்கடலை", "चना (छोले)", 'dal', 0),
 'green_moong': ("Whole green moong", "பச்சைப் பயறு", "साबुत हरी मूंग", 'dal', 0),
 'rajma': ("Rajma", "ராஜ்மா", "राजमा", 'dal', 0),
 'dry_peas': ("Dried peas", "உலர் பட்டாணி", "सूखी मटर", 'dal', 0),
 'masoor': ("Masoor dal", "மசூர் பருப்பு", "मसूर दाल", 'dal', 0),
 'onion': ("Onion", "பெரிய வெங்காயம்", "प्याज़", 'veg', 0),
 'small_onion': ("Small onion (shallots)", "சின்ன வெங்காயம்", "छोटा प्याज़", 'veg', 0),
 'tomato': ("Tomato", "தக்காளி", "टमाटर", 'veg', 0),
 'potato': ("Potato", "உருளைக்கிழங்கு", "आलू", 'veg', 0),
 'carrot': ("Carrot", "கேரட்", "गाजर", 'veg', 0),
 'beans': ("Beans", "பீன்ஸ்", "बीन्स", 'veg', 0),
 'cabbage': ("Cabbage", "முட்டைக்கோஸ்", "पत्तागोभी", 'veg', 0),
 'cauliflower': ("Cauliflower", "காலிஃபிளவர்", "फूलगोभी", 'veg', 0),
 'brinjal': ("Brinjal", "கத்தரிக்காய்", "बैंगन", 'veg', 0),
 'drumstick': ("Drumstick", "முருங்கைக்காய்", "सहजन (ड्रमस्टिक)", 'veg', 0),
 'pumpkin': ("Yellow pumpkin", "பரங்கிக்காய்", "कद्दू", 'veg', 0),
 'ash_gourd': ("Ash gourd", "வெண்பூசணி", "पेठा (सफ़ेद कद्दू)", 'veg', 0),
 'bottle_gourd': ("Bottle gourd", "சுரைக்காய்", "लौकी", 'veg', 0),
 'okra': ("Ladies finger (okra)", "வெண்டைக்காய்", "भिंडी", 'veg', 0),
 'peas': ("Green peas", "பச்சைப் பட்டாணி", "हरी मटर", 'veg', 0),
 'cucumber': ("Cucumber", "வெள்ளரிக்காய்", "खीरा", 'veg', 0),
 'radish': ("Radish", "முள்ளங்கி", "मूली", 'veg', 0),
 'capsicum': ("Capsicum", "குடைமிளகாய்", "शिमला मिर्च", 'veg', 0),
 'spinach': ("Spinach (palak)", "பசலைக் கீரை", "पालक", 'veg', 0),
 'greens': ("Greens (keerai)", "கீரை", "साग", 'veg', 0),
 'raw_banana': ("Raw banana", "வாழைக்காய்", "कच्चा केला", 'veg', 0),
 'yam': ("Yam", "சேனைக்கிழங்கு", "सूरन (जिमीकंद)", 'veg', 0),
 'chow_chow': ("Chow chow", "சௌசௌ", "चाउ-चाउ (चायोट)", 'veg', 0),
 'mixed_veg': ("Vegetables of your choice (beans, carrot, cabbage…)", "விரும்பிய காய்கறிகள் (பீன்ஸ், கேரட், முட்டைக்கோஸ்…)", "अपनी पसंद की सब्ज़ियाँ (बीन्स, गाजर, पत्तागोभी…)", 'veg', 0),
 'green_chilli': ("Green chillies", "பச்சை மிளகாய்", "हरी मिर्च", 'veg', 0),
 'ginger': ("Ginger", "இஞ்சி", "अदरक", 'veg', 0),
 'garlic': ("Garlic", "பூண்டு", "लहसुन", 'veg', 0),
 'coriander': ("Coriander leaves", "கொத்தமல்லித் தழை", "हरा धनिया", 'veg', 0),
 'mint': ("Mint leaves", "புதினா", "पुदीना", 'veg', 0),
 'lemon': ("Lemons", "எலுமிச்சை", "नींबू", 'veg', 15),
 'banana': ("Bananas", "வாழைப்பழம்", "केले", 'fruit', 118),
 'apple': ("Apples", "ஆப்பிள்", "सेब", 'fruit', 182),
 'guava': ("Guavas", "கொய்யா", "अमरूद", 'fruit', 100),
 'papaya': ("Papaya", "பப்பாளி", "पपीता", 'fruit', 0),
 'milk': ("Milk", "பால்", "दूध", 'dairy', -1),
 'curd': ("Curd", "தயிர்", "दही", 'dairy', 0),
 'paneer': ("Paneer", "பனீர்", "पनीर", 'dairy', 0),
 'ghee': ("Ghee", "நெய்", "घी", 'dairy', 0),
 'butter': ("Butter", "வெண்ணெய்", "मक्खन", 'dairy', 0),
 'cream': ("Fresh cream", "கிரீம்", "क्रीम (मलाई)", 'dairy', 0),
 'eggs': ("Eggs", "முட்டை", "अंडे", 'meat', 50),
 'chicken': ("Chicken", "கோழிக்கறி (சிக்கன்)", "चिकन", 'meat', 0),
 'fish': ("Fish", "மீன்", "मछली", 'meat', 0),
 'mutton': ("Mutton", "ஆட்டுக்கறி (மட்டன்)", "मटन", 'meat', 0),
 'oil': ("Cooking oil", "சமையல் எண்ணெய்", "खाना पकाने का तेल", 'oil', -1),
 'coconut_oil': ("Coconut oil", "தேங்காய் எண்ணெய்", "नारियल तेल", 'oil', -1),
 'coconut': ("Coconut", "தேங்காய்", "नारियल", 'oil', 250),
 'dry_coconut': ("Dry coconut (copra)", "கொப்பரைத் தேங்காய்", "सूखा नारियल (गोला)", 'oil', 0),
 'peanuts': ("Groundnuts", "வேர்க்கடலை", "मूंगफली", 'oil', 0),
 'almonds': ("Almonds", "பாதாம்", "बादाम", 'oil', 0),
 'cashew': ("Cashews", "முந்திரி", "काजू", 'oil', 0),
 'tamarind': ("Tamarind", "புளி", "इमली", 'pantry', 0),
 'jaggery': ("Jaggery", "வெல்லம்", "गुड़", 'pantry', 0),
 'sugar': ("Sugar", "சர்க்கரை", "चीनी", 'pantry', 0),
 'tea': ("Tea powder", "டீத்தூள்", "चाय पत्ती", 'pantry', 0),
 'coffee': ("Coffee powder", "காபித்தூள்", "कॉफ़ी पाउडर", 'pantry', 0),
 'raisins': ("Raisins", "உலர் திராட்சை", "किशमिश", 'pantry', 0),
 'mustard': ("Mustard seeds", "கடுகு", "राई (सरसों)", 'spice', 0),
 'cumin': ("Cumin seeds", "சீரகம்", "जीरा", 'spice', 0),
 'pepper': ("Black pepper", "மிளகு", "काली मिर्च", 'spice', 0),
 'red_chilli': ("Red chillies / chilli powder", "காய்ந்த மிளகாய் / மிளகாய்த் தூள்", "लाल मिर्च / मिर्च पाउडर", 'spice', 0),
 'coriander_seed': ("Coriander seeds / powder", "தனியா / மல்லித் தூள்", "धनिया (साबुत / पाउडर)", 'spice', 0),
 'turmeric': ("Turmeric powder", "மஞ்சள் தூள்", "हल्दी", 'spice', 0),
 'fenugreek': ("Fenugreek seeds", "வெந்தயம்", "मेथी दाना", 'spice', 0),
 'hing': ("Asafoetida (hing)", "பெருங்காயம்", "हींग", 'spice', 0),
 'cardamom': ("Cardamom", "ஏலக்காய்", "इलायची", 'spice', 0),
 'cloves': ("Cloves", "கிராம்பு", "लौंग", 'spice', 0),
 'curry_leaves': ("Curry leaves", "கறிவேப்பிலை", "करी पत्ता", 'spice', 0),
 'garam': ("Garam masala", "கரம் மசாலா", "गरम मसाला", 'spice', 0),
 'sesame': ("Sesame seeds", "எள்", "तिल", 'spice', 0),
 'salt': ("Salt", "உப்பு", "नमक", 'spice', 0),
}
CODE = {
 'A015': 'rice', 'A014': 'idli_rice', 'A013': 'red_rice', 'A019': 'atta', 'A018': 'maida', 'A022': 'rava', 'A021': 'samba_rava',
 'A023': 'semiya', 'A024': 'semiya', 'A010': 'ragi', 'A003': 'kambu', 'A016': 'samai', 'A017': 'varagu', 'A011': 'poha', 'OATS': 'oats', 'BREAD': 'bread',
 'B021': 'toor', 'B010': 'moong', 'B003': 'urad', 'B001': 'chana_dal', 'ROASTGRAM': 'pottukadalai', 'BESAN': 'besan', 'B002': 'chickpeas',
 'B011': 'green_moong', 'B020': 'rajma', 'B017': 'dry_peas', 'B013': 'masoor',
 'G017': 'onion', 'G018': 'small_onion', 'D076': 'tomato', 'F006': 'potato', 'F002': 'carrot', 'D049': 'beans', 'C015': 'cabbage',
 'D036': 'cauliflower', 'D031': 'brinjal', 'D046': 'drumstick', 'D066': 'pumpkin', 'D001': 'ash_gourd', 'D007': 'bottle_gourd', 'D056': 'okra',
 'D061': 'peas', 'D043': 'cucumber', 'F010': 'radish', 'D033': 'capsicum', 'C033': 'spinach', 'C002': 'greens', 'D063': 'raw_banana',
 'F017': 'yam', 'D038': 'chow_chow', 'MIXVEG': 'mixed_veg', 'G008': 'green_chilli', 'G014': 'ginger', 'G011': 'garlic', 'G009': 'coriander',
 'G016': 'mint', 'E033': 'lemon', 'E012': 'banana', 'E001': 'apple', 'E028': 'guava', 'E049': 'papaya',
 'L002': 'milk', 'CURD': 'curd', 'L003': 'paneer', 'T013': 'ghee', 'BUTTER': 'butter', 'CREAM': 'cream',
 'M001': 'eggs', 'M004': 'eggs', 'N001': 'chicken', 'N003': 'chicken', 'P034': 'fish', 'O001': 'mutton',
 'T005': 'oil', 'T004': 'oil', 'T011': 'oil', 'T001': 'coconut_oil', 'H007': 'coconut', 'H006': 'dry_coconut', 'H012': 'peanuts',
 'H001': 'almonds', 'H005': 'cashew', 'E064': 'tamarind', 'I001': 'jaggery', 'SUGAR': 'sugar', 'TEA': 'tea', 'COFFEE_P': 'coffee', 'E057': 'raisins',
 'H013': 'mustard', 'G025': 'cumin', 'G031': 'pepper', 'G022': 'red_chilli', 'G024': 'coriander_seed', 'G033': 'turmeric', 'G026': 'fenugreek',
 'G019': 'hing', 'G020': 'cardamom', 'G023': 'cloves', 'G010': 'curry_leaves', 'SALT': 'salt', 'GARAM': 'garam', 'H011': 'sesame',
}

def an(k, **over):
    d = AN[k]; ing = dict(d[5]); ing.update(over); return {k2: v for k2, v in ing.items() if v}
# typical home recipes for the app's own base dishes (one batch, raw grams; WATER = water added)
# ('cal', recipe) = cooked weight from the dish's calories; ('one', recipe) = bought and eaten as it is
BASE = {
 'idli': ('cal', {'A014': 100, 'B003': 25, 'G026': 1, 'SALT': 3, 'WATER': 150}),
 'dosa': ('cal', {'A014': 100, 'B003': 25, 'G026': 1, 'SALT': 3, 'WATER': 180, 'T005': 12}),
 'chutney': ('cal', an('coconut_chutney_home', B001=0, ROASTGRAM=20)),
 'sambar': ('cal', an('sambar_home')),
 'pongal': ('cal', an('ven_pongal')),
 'upma': ('cal', {'A022': 100, 'T005': 15, 'G017': 50, 'G008': 5, 'G014': 3, 'H013': 1, 'B003': 3, 'B001': 3, 'G010': 2, 'MIXVEG': 40, 'SALT': 4, 'WATER': 250}),
 'appam': ('cal', {'A015': 100, 'H007': 30, 'SUGAR': 5, 'SALT': 2, 'WATER': 150, 'T005': 3}),
 'oats': ('cal', {'OATS': 40, 'L002': 200, 'WATER': 60}),
 'almonds': ('one', {'H001': 100}),
 'omelette': ('cal', {'M001': 100, 'G017': 15, 'G008': 2, 'D076': 10, 'T005': 5, 'SALT': 1}),
 'bread': ('one', {'BREAD': 100}),
 'tea': ('cal', {'L002': 50, 'TEA': 2, 'SUGAR': 7, 'WATER': 100}),
 'teanosugar': ('cal', {'L002': 50, 'TEA': 2, 'WATER': 100}),
 'coffee': ('cal', {'L002': 100, 'COFFEE_P': 3, 'SUGAR': 7, 'WATER': 50}),
 'coffeenosugar': ('cal', {'L002': 100, 'COFFEE_P': 3, 'WATER': 50}),
 'egg': ('one', {'M004': 100}),
 'milk': ('one', {'L002': 100}),
 'paratha': ('cal', {'A019': 100, 'T005': 12, 'SALT': 1, 'WATER': 55}),
 'curd': ('one', {'CURD': 100}),
 'poha': ('cal', {'A011': 100, 'G017': 50, 'H012': 15, 'T005': 15, 'G008': 5, 'H013': 1, 'G010': 2, 'G033': 1, 'E033': 5, 'SALT': 3, 'WATER': 60}),
 # INDB recipes (ingredient lists from INDB's recipes file)
 'OSR100': ('cal', {'BESAN': 100, 'D076': 25, 'G017': 30, 'G009': 4, 'G014': 6.3, 'G008': 3, 'G022': 0.5, 'G033': 1.5, 'T005': 3.75, 'SALT': 3, 'WATER': 137}),
 'BFP046': ('cal', {'B003': 5, 'B010': 50, 'F006': 65, 'G008': 13.3, 'G009': 10, 'G010': 1, 'G014': 3, 'G017': 25, 'G019': 0.5, 'G025': 2, 'G033': 2, 'E033': 8, 'T005': 10, 'SALT': 4.5, 'WATER': 30}),
 'ASC474': ('cal', {'G008': 3.3, 'G009': 2, 'G014': 6.3, 'H013': 1, 'BESAN': 150, 'CURD': 150, 'T005': 5, 'SALT': 3}),
 'ASC273': ('cal', {'D043': 50, 'G008': 1.7, 'G025': 0.3, 'CURD': 100, 'G022': 0.3, 'SALT': 1.5}),
 'BFP152': ('cal', {'A015': 50, 'A014': 50, 'B003': 30, 'C015': 25, 'D076': 25, 'F002': 25, 'G008': 6.7, 'G010': 2, 'G017': 25, 'G026': 1, 'T005': 15, 'BUTTER': 14, 'SALT': 4.5, 'WATER': 150}),
 'rice': ('cal', an('white_rice')),
 'poriyal': ('cal', {'MIXVEG': 300, 'H007': 25, 'T005': 10, 'H013': 2, 'B003': 3, 'G010': 1, 'G008': 4, 'SALT': 4, 'WATER': 30}),
 'rasam': ('cal', an('rasam_tomato')),
 'kootu': ('cal', an('kootu')),
 'buttermilk': ('cal', {'CURD': 35, 'WATER': 65, 'G010': 0.5, 'G014': 0.5, 'SALT': 0.5}),
 'ragi': ('cal', an('ragi_kali')),
 'curdrice': ('cal', {'A015': 100, 'WATER': 250, 'CURD': 250, 'L002': 50, 'T005': 5, 'H013': 1, 'G010': 1, 'G008': 3, 'G014': 3, 'SALT': 4}),
 'fishcurry': ('cal', an('meen_kuzhambu')),
 'chickencurry': ('cal', an('chicken_curry_home')),
 'salad': ('cal', {'D043': 60, 'F002': 30, 'D076': 10, 'E033': 3, 'SALT': 1}),
 'chapati': ('cal', {'A019': 100, 'WATER': 60, 'T005': 3, 'SALT': 1}),
 'dal': ('cal', an('dal_tadka')),
 'sabzi': ('cal', {'MIXVEG': 300, 'G017': 50, 'D076': 50, 'T005': 15, 'G025': 1, 'G033': 1, 'G022': 1, 'G024': 1, 'G014': 3, 'G011': 3, 'SALT': 5, 'WATER': 50}),
 'rajma': ('cal', {'B020': 100, 'G017': 60, 'D076': 80, 'T005': 15, 'G014': 5, 'G011': 5, 'G025': 1, 'G033': 1, 'G022': 2, 'GARAM': 1, 'SALT': 5, 'WATER': 500}),
 'chana': ('cal', an('chole', GARAM=1)),
 'palak': ('cal', {'C033': 250, 'L003': 100, 'G017': 40, 'D076': 40, 'T005': 10, 'CREAM': 15, 'G014': 5, 'G011': 5, 'G008': 3, 'G025': 1, 'GARAM': 1, 'SALT': 4, 'WATER': 50}),
 'khichdi': ('cal', {'A015': 60, 'B010': 40, 'T013': 10, 'G025': 1, 'G033': 1, 'G014': 3, 'MIXVEG': 40, 'SALT': 4, 'WATER': 400}),
 'vegbiryani': ('cal', an('ss_veg_biryani', GARAM=2)),
 'chickenbiryani': ('cal', an('chicken_biryani', GARAM=2)),
 'sundal': ('cal', an('sundal')),
 'peanuts': ('one', {'H012': 100}),
 'guava': ('one', {'E028': 100}),
 'sprouts': ('cal', an('sprouts_salad')),
 'banana': ('one', {'E012': 100}),
 'apple': ('one', {'E001': 100}),
 'papaya': ('one', {'E049': 100}),
 'grilledchicken': ('yield', an('grilled_chicken'), .72),
 'paneer': ('one', {'L003': 100}),
}

def per100(ing, cooked):
    out, sp = {}, set()
    for code, g in ing.items():
        if code == 'WATER': continue
        it = CODE[code]
        if ITEMS[it][3] == 'spice': sp.add(it); continue
        out[it] = out.get(it, 0) + g / cooked * 100
    return out, sp

GD, report = {}, []
for did, info in KCAL.items():
    if did.startswith('AN_'):
        d = AN[did[3:]]; ing = d[5]; y = d[6]; fry = d[8] if len(d) > 8 else 0
        W = sum(ing.values()); cooked = W * y + fry
        ing = dict(ing)
        if fry: ing['T005'] = ing.get('T005', 0) + fry
        how = 'recipe'
    else:
        mode, ing = BASE[did][:2]
        W = sum(ing.values())
        if mode == 'yield':
            cooked = W * BASE[did][2]; how = f"yield {BASE[did][2]}"
        elif mode == 'one':
            cooked = W; how = 'as is'
        else:
            K = sum(kc(c) * g / 100 for c, g in ing.items())
            cooked = K / KCAL[did]['kcal'] * 100; how = f"cal {cooked / W:.2f}x raw"
    o, sp = per100(ing, cooked)
    GD[did] = (o, sp)
    report.append(f"{did:22} {how:16} " + ", ".join(f"{k} {v:.1f}" for k, v in sorted(o.items(), key=lambda x: -x[1])))

USED = {i for o, sp in GD.values() for i in list(o) + list(sp)}
# compact JS: GDISH[id] = "item:g100,item:g100|spice,spice"
def js_str(s): return json.dumps(s, ensure_ascii=False)
lines = ["// grocery items: [English, Tamil, Hindi, shop group, grams per piece (0 = by weight, -1 = by volume)]",
         "const GITEMS={" + ",".join(f"{k}:{js_str(list(v))}" for k, v in ITEMS.items() if k in USED) + "};",
         "// raw ingredients to buy per 100 g of each cooked dish (after | : spices and salt, no amounts)",
         "const GDISH={" + ",".join(
             f"{k}:{js_str(','.join(f'{i}:{round(g, 1)}' for i, g in sorted(o.items(), key=lambda x: -x[1]) if round(g, 1) > 0) + '|' + ','.join(sorted(sp)))}"
             for k, (o, sp) in GD.items()) + "};"]
open("grocery.js", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(report))
print(len(GD), "dishes;", sum(len(l) for l in lines), "bytes")
unused = [k for k in ITEMS if not any(k in o or k in sp for o, sp in GD.values())]
print("items not used by any dish:", unused)
