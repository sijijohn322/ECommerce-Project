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

        "state": "teststate",
        "city": "testcity",

        "zipcode": "109863",
        "mobile": "1123000221"
    }