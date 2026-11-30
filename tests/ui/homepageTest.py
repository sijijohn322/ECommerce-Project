from pages.homepage import HomePage

def test_home_page_load(page):

    home = HomePage(page)

    page.goto(BASE_URL)
    home.navigate()
    print(home.get_title())
    assert "Automation Exercise" in home.get_title()

    BASE_URL = "https://automationexercise.com"


    

    