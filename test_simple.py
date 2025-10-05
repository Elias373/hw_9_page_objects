from pages.practice_form_page import PracticeFormPage
from models.user import User


def test_simple(open_browser):
    user = User(
        first_name='Ivan',
        last_name='Ivanov',
        email='ivanov@example.com',
        phone='1234567890',
        gender='Male',
        date_of_birth='07 August,1996',
        subjects='English',
        hobbies='Sports',
        picture='test_file.txt',
        address='Address1',
        state='NCR',
        city='Delhi'
    )

    page = PracticeFormPage()

    page.open()
    page.register(user)
    page.submit()
    page.should_have_registered(user)










