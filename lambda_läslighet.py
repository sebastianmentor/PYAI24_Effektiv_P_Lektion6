rutor_av_jämna = list(map(lambda x: x*x, (x for x in range(10) if x % 2 == 0)))
# Ofta tydligare så här:
rutor_av_jämna2 = [x*x for x in range(10) if x % 2 == 0]


######
elever = [
    {"namn": "Sara", "poäng": 90},
    {"namn": "Adam", "poäng": 90},
    {"namn": "Bea",  "poäng": 75},
    {"namn": "Bea",  "poäng": 66}
]
# Primärt poäng (fallande), sekundärt namn (stigande)
res = sorted(elever, key=lambda e:  (e["namn"], -e["poäng"]))
# [{'namn': 'Adam', 'poäng': 90}, {'namn': 'Sara', 'poäng': 90}, {'namn': 'Bea', 'poäng': 75}]
print(res)