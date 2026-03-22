import requests
import pandas as pd
from urllib.parse import quote

API_KEY = "ENTER YOUR API KEY"  
titles = ['Top Gun: Maverick', 
          'Barbie',
          'The Super Mario Bros. Movie',
          'Jurassic World Dominion',
          'Minions: The Rise of Gru',
          'Oppenheimer',
          'F9',
          'Fast X',
          'Spider-Man: Across the Spider-Verse',
          'Mission: Impossible - Dead Reckoning Part One']


#params = {"apikey": API_KEY, "t": "Onward", "type": "movie"}
#r = requests.get("https://www.omdbapi.com/", params=params, timeout=20).json()
#print(r)

rows = []
for t in titles:
    url = f"http://www.omdbapi.com/?apikey={API_KEY}&t={quote(t)}"
    r = requests.get(url, timeout=20).json()
    if r.get("Response") == "True":
        rows.append({
            "title": r.get("Title"),
            "year": r.get("Year"),
            "genre": r.get("Genre"),
            "mpaa_rating": r.get("Rated"),
            "Production": r.get("Production"),
            "Country": r.get("Country"),
            "Type": r.get("Type"),
            "BoxOffice": r.get("BoxOffice"),
            "Date Released": r.get("Released"),
            
            
        })
    else:
        rows.append({"title": t, "year": None, "genre": None, "mpaa_rating": None})

df = pd.DataFrame(rows)
print(df.to_string(index=False))



