# --- TASK-1 ---
import json

user_profile = {
    "name": "Akhil",
    "age": 21,
    "email": "akhilkambhamsetty@gmail.com",
    "is_active": True,
    "skills": ["Python", "Cybersecurity", "Machine Learning"]
}

json_data = json.dumps(user_profile, indent=4)

print(json_data)

# --- TASK-2 ---
import json

api_response = '{"status": "success", "data": {"user_id": 101, "username": "alex99", "score": 87.5}}'

data = json.loads(api_response)

username = data["data"]["username"]
score = data["data"]["score"]

print("Username:", username)
print("Score:", score)

print(f"User {username} scored {score} points")

# ---TASK-3 ---
import json

user = {
    "name": "Priya",
    "address": {
        "city": "Bengaluru",
        "state": "Karnataka",
        "zip": "560001"
    }
}

city = user["address"]["city"]
zip_code = user["address"]["zip"]

print("City:", city)
print("ZIP Code:", zip_code)

user["address"]["country"] = "India"

print("\nUpdated JSON:")
print(json.dumps(user, indent=4))