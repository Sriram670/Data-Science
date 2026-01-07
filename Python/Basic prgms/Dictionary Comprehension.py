place=[('New Delhi','India'),('Los Angels','America'),('London','United Kingdom')]
city_country=dict(place)
print(city_country)
"""flipped={}
for country,city in city_country.items():
    flipped[city]=country
print(flipped)"""
    
flipped=dict((country,city) for city,country in city_country.items())
print(flipped)

