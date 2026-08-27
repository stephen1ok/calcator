

# planets there hours


ORBITAL_PERIODS = {
   "mercury": 0.241,
   "venus": 0.615,
   "earth": 1.000,
   "mars": 1.881,
   "jupiter": 11.862,
   "saturn": 29.457,
   "uranus": 84.017,
   "neptune": 164.791,
   "pluto": 248.59,

 }

#the planets days on earth

def get_age_input():
    """keep asking until the user enters a valid, non_negative age."""
    while True:
        raw  = input("Enter your age in earth years(or 'q' to quit) ").strip()
        if raw.lower()in ("q","quit","exit"):
            return None
               
        try:
             age = float(raw) 
             if age < 0 :
                print("Age cannot be negative. try again.\n")
                continue
             return age
        except ValueError :
         print("that's not a valid number. Try again.\n")
   

def calculate_age_on_planets(earth_age):
   """Return a dict of {planet: age_in_planet_years}"""
   return {planet: earth_age / period for planet, period in ORBITAL_PERIODS.items()}


def print_age_table(earth_age, ages):
    print(f"\nif you are { earth_age :g} Earth years old, you age would be:\n")
    print(f"{'planet':<10} | {'age':>1}")
    print("_" * 25)
    for planet, age in ages .items():
           print(f"{planet:<10} | {age:>12,.2f}")
    print()
   
   
def main():
    print("===plant Age claculator===")
    print("find out how old you' d be on every planet in the solar system!\n" ) 
    
while True:
   earth_age = get_age_input()
   if earth_age is None:    
      print("Goodbye!")
      break
   
   ages = calculate_age_on_planets(earth_age)  
   print_age_table(earth_age, ages)


if __name__ == "__main__":
   main()