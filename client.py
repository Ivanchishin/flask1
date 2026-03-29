import requests


def add_data():
    url = "http://127.0.0.1:5000/advert"
    data = {
        "title": "Продам велосипед",
        "description": "Почти новый",
        "owner": "user1"
    }
    response = requests.post(url, json=data)

    print(response.status_code)
    print(response.json())


def get_data(id):
    url = f"http://127.0.0.1:5000/advert/{id}"

    response = requests.get(url)

    print(response.status_code)
    print(response.json())


def delete_data(id):
    url = f"http://127.0.0.1:5000/advert/{id}"

    response = requests.delete(url)

    print(response.status_code)
    print(response.json())


if __name__ == '__main__':
    add_data()
    get_data(1)
    delete_data(1)
