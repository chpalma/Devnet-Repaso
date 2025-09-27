# /Users/chpalma/Desktop/Devnet/DEVNET-REPASO/api_client.py
import requests
import json
import time

BASE_URL = "http://localhost:8000/topics/"

def get_all_topics():
    print("\n--- GET All Topics ---")
    response = requests.get(BASE_URL)
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except json.JSONDecodeError:
        print(f"Response (non-JSON): {response.text}")
    return response.json()

def get_topic_by_id(topic_id: int):
    print(f"\n--- GET Topic by ID: {topic_id} ---")
    url = f"{BASE_URL}{topic_id}"
    response = requests.get(url)
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except json.JSONDecodeError:
        print(f"Response (non-JSON): {response.text}")
    return response.json()

def create_topic(name: str):
    print(f"\n--- POST Create Topic: {name} ---")
    data = {"name": name}
    response = requests.post(BASE_URL, json=data)
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except json.JSONDecodeError:
        print(f"Response (non-JSON): {response.text}")
    return response.json()

def update_topic(topic_id: int, new_name: str):
    print(f"\n--- PUT Update Topic ID: {topic_id} to {new_name} ---")
    url = f"{BASE_URL}{topic_id}"
    data = {"name": new_name}
    response = requests.put(url, json=data)
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except json.JSONDecodeError:
        print(f"Response (non-JSON): {response.text}")
    return response.json()

def patch_topic(topic_id: int, new_name: str):
    print(f"\n--- PATCH Update Topic ID: {topic_id} to {new_name} ---")
    url = f"{BASE_URL}{topic_id}"
    data = {"name": new_name}
    response = requests.patch(url, json=data)
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except json.JSONDecodeError:
        print(f"Response (non-JSON): {response.text}")
    return response.json()

def delete_topic(topic_id: int):
    print(f"\n--- DELETE Topic ID: {topic_id} ---")
    url = f"{BASE_URL}{topic_id}"
    response = requests.delete(url)
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except json.JSONDecodeError:
        print(f"Response (non-JSON): {response.text}")
    return response.json()

if __name__ == "__main__":
    print("--- Starting API Client Demo ---")
    print("Ensuring Docker Compose services are up... (Please check manually if not)")
    time.sleep(5) # Dar tiempo a que los servicios se estabilicen

    # 1. Obtener todos los topics
    topics_initial = get_all_topics()

    # 2. Crear un nuevo topic
    new_topic_data = create_topic("Python Requests")
    new_topic_id = None
    if new_topic_data and "id" in new_topic_data:
        new_topic_id = new_topic_data["id"]
        print(f"Created new topic with ID: {new_topic_id}")
    else:
        print("Failed to create topic or ID not returned.")

    time.sleep(1)

    # 3. Obtener el topic recién creado por ID
    if new_topic_id:
        get_topic_by_id(new_topic_id)
    else:
        print("Skipping GET by ID as no new topic was created.")

    time.sleep(1)

    # 4. Actualizar un topic existente (PUT)
    if new_topic_id:
        update_topic(new_topic_id, "Python Automation")
    else:
        print("Skipping PUT as no new topic was created.")

    time.sleep(1)

    # 5. Actualizar parcialmente un topic existente (PATCH)
    if new_topic_id:
        patch_topic(new_topic_id, "DevNet Scripting")
    else:
        print("Skipping PATCH as no new topic was created.")

    time.sleep(1)

    # 6. Obtener todos los topics de nuevo para ver los cambios
    get_all_topics()

    time.sleep(1)

    # 7. Eliminar un topic
    if new_topic_id:
        delete_topic(new_topic_id)
        print(f"Attempted to delete topic with ID: {new_topic_id}")
    else:
        print("Skipping DELETE as no new topic was created.")

    time.sleep(1)

    # 8. Intentar obtener el topic eliminado (debería dar 404)
    if new_topic_id:
        get_topic_by_id(new_topic_id)
    else:
        print("Skipping GET (after DELETE) as no new topic was created.")

    print("\n--- API Client Demo Finished ---")

    