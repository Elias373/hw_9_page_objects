

from pages.practice_form_page import PracticeFormPage


def test_simple(open_browser):
    page = PracticeFormPage()
    page.open()

    page.fill_first_name('Ivan')
    page.fill_last_name('Ivanov')
    page.fill_email('ivanov@example.com')
    page.select_gender()
    page.fill_number('1234567890')
    page.select_date_of_birth()
    page.select_subject('English')
    page.select_hobbies()
    page.import_file()
    page.select_adress('Address1')
    page.select_state('NCR')
    page.select_city('Delhi')

    page.submit()
    page.should_have_registered()












