import os
from selene import browser, be, have, command


def test_form(open_browser):
        browser.open('/automation-practice-form')
        browser.element('.practice-form-wrapper').perform(command.js.scroll_into_view)
        browser.element('#firstName').type('Ivan')
        browser.element('#lastName').type('Ivanov')
        browser.element('#userEmail').type('ivanov@example.com')
        browser.element('[for="gender-radio-1"]').click()
        browser.element('#userNumber').type('1234567890')

        browser.element('#dateOfBirthInput').click()
        browser.element('.react-datepicker__year-select').click()
        browser.element('.react-datepicker__year-select option[value="1996"]').click()
        browser.element('.react-datepicker__month-select').click()
        browser.element('.react-datepicker__month-select option[value="7"]').click()
        browser.element('.react-datepicker__day--007').click()

        browser.element('#subjectsInput').type('English').press_enter()
        browser.element('[for="hobbies-checkbox-1"]').click()
        browser.element('#uploadPicture').set_value(os.path.abspath('test_file.txt'))
        browser.element('#currentAddress').type('Address1')
        browser.element('#react-select-3-input').type('NCR').press_enter()
        browser.element('#react-select-4-input').type('Delhi').press_enter()

        browser.element('#submit').click()

        browser.element('.modal-content').should(be.visible)
        browser.all('td').should(have.texts([
            'Student Name', 'Ivan Ivanov',
            'Student Email', 'ivanov@example.com',
            'Gender', 'Male',
            'Mobile', '1234567890',
            'Date of Birth', '07 August,1996',
            'Subjects', 'English',
            'Hobbies', 'Sports',
            'Picture', 'test_file.txt',
            'Address', 'Address1',
            'State and City', 'NCR Delhi'
        ]))









