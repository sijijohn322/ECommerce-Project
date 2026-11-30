from faker import Faker

fake = Faker()

def generate_user():

    return {
        "name": fake.first_name(),
        "email": fake.email(),
        "password": "testuser49q@gmail.com",

        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "company": "UST",

        "address1": "testadd",
        "address2": "Test Tech Park",

        "country": "India",

        "state": "Karnataka",
        "city": "testcity",

        "zipcode": "600008",
        "mobile": "9876111210"
    }