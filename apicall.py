import requests

# 1. Define the API endpoint URL
url = "http://127.0.0.1:8000"

# 2. Send the GET request
response = requests.get(url+"/view")  # Assuming you want to call the /view endpoint from api1.py

# 3. Check if the request succeeded (Status Code 200 = OK)
if response.status_code == 200:
    # 4. Convert the JSON response into a Python dictionary
    data = response.json()
    
    # 5. Access and use the data like any normal dictionary
    print(data)  # This will print the entire employee dictionary
else:
    print(f"Failed to fetch data. Status code: {response.status_code}")