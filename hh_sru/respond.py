from selenium.webdriver.common.by import By
import selenium.webdriver.support.expected_conditions
import selenium.webdriver.remote.webdriver
import selenium.common.exceptions
import hh_sru.vacancy
import hh_sru.config
import rich


def click_respond(vacancy: hh_sru.vacancy.Vacancy) -> None:
    rich.print('󰖟 loading page', vacancy.url)
    hh_sru.config.driver.get(vacancy.url)
    response_button = hh_sru.config.driver_wait.until(
        selenium.webdriver.support.expected_conditions
        .presence_of_element_located((
            By.CSS_SELECTOR,
            f'[href^="/applicant/vacancy_response?vacancyId={vacancy.id}"]'
        ))
    )
    response_button.click()
    while True:
        if hh_sru.config.driver_wait.until(find_buttons):
            break
    input()
    exit()


def find_buttons(
    driver: selenium.webdriver.remote.webdriver.WebDriver,
) -> bool:
    relocation_warning = driver.find_elements(
        By.CSS_SELECTOR,
        '[data-qa="relocation-warning-confirm"]',
    )
    if relocation_warning:
        relocation_warning[0].click()
    response_toggle = driver.find_elements(
        By.CSS_SELECTOR,
        '[data-qa="vacancy-response-letter-toggle"]',
    )
    if response_toggle:
        response_toggle[0].click()
    return cover_letter(driver)


def cover_letter(
    driver: selenium.webdriver.remote.webdriver.WebDriver,
) -> bool:
    forms = driver.find_elements(
        By.CSS_SELECTOR,
        '[action="/applicant/vacancy_response/edit_ajax"]',
    )
    if not forms:
        return False
    textarea = forms[0].find_element(By.NAME, 'text')
    textarea.clear()
    textarea.send_keys(hh_sru.config.vacancy_respond_text)

    send_button = forms[0].find_element(
        By.CSS_SELECTOR,
        '[data-qa="vacancy-response-letter-submit"]',
    )
    send_button.click()

    return True
