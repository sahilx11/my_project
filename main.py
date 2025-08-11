import requests

KEY_ToAPI = "049ecbee7dbf367366eeb62d63dec9b4"

country_url = "http://api.positionstack.com/v1/forward"

def fetch_latlon(country): #defines a function fetch data which takes a country name as input#just a print statement to show that the function is working
 #example of calling the function with a country na

    #variables i made which makes it easier for me 
    key = KEY_ToAPI
    location = country
    maximum_answers = 5


# the inputs or the filters which the API expects
    params = {
        "access_key": key,
        "query": location, 
        "limit": maximum_answers,
    } 
  #this is a way to request the API with the parameters which i defined above $$
    response = requests.get(country_url, params=params, timeout=10)
    if response.status_code != 200: 

        print("Something seems to be wrong with the api request ")

        return None # raises an error if the request failed
    
    data = response.json() #converts the api response to json form

    lat_value = (data["data"][0]['latitude'])  

    lon_value = (data["data"][0]['longitude'])
    return lat_value, lon_value 
#after lunch 
def fetch_temp(lat, lon):
    weather_url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True #without this the api will not be able to fetch the actual weather
    }
    response = requests.get(weather_url, params=params, timeout=10)
    if response.status_code != 200:
        print("Something seems to be wrong with the weather api request")
        return None 
    data = response.json()
    temp_value = data["current_weather"]["temperature"] # this is the temperature value which i want to return
    return temp_value #returns the temperature value

    


country_name = input("Enter a country name: ") #this is the input which the user will give i

var,exc = fetch_latlon(country_name) 

eyd = fetch_temp(var, exc) #calls the function fetch_temp with the lat and lon values returned by fetch_latlon
print(eyd)

 









   
    





    

 

