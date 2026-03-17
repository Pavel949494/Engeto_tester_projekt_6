"""
main_testy.py: šestý projekt do Engeto Online Python Akademie

author: Pavel Dostalík
email: pavel.dostalík94@gmail.com
"""

import re

from playwright.sync_api import Page, expect

#Pomocná funkce
def zavri_cookies(page: Page):
    cookies_souhlas = "#cookiescript_accept"
    try:
        page.locator(cookies_souhlas).click(timeout=3000)
    except Exception:
        pass


#Test 1: 
def test_navigace_na_vyukovy_portal(page: Page):
    """Testuje, že na engeto.cz lze v menu najet myší na 'Výukový portál' 
    a kliknutím se dostat na přihlášení."""
    #Zobrazení testované stránky
    page.goto("https://engeto.cz/")
    zavri_cookies(page)
    
    # Najít na  stránce prvek 'Výukový portál' v menu.
    portal_link = page.get_by_role("link", name="Výukový portál")
    
    # KROK: Kliknout na výukový portal
    portal_link.click()
    
    # Ověřit, že se načte přihlašovací obrazovka.
    expected_url_part = "https://portal.engeto.com/lobby/sign-in"
    expect(page).to_have_url(re.compile(expected_url_part))
    

#TEST 2
def test_obsah_prihlasovaci_stranky(page: Page):
    """Ověří, že přihlašovací stránka Auth0 obsahuje tlačítko pro přihlášení
    pomocí e-mailu a hesla, a že je toto tlačítko viditelné pro uživatele.
    """ 
    #Zobrazení testované stránky
    page.goto("https://engeto.cz/")
    zavri_cookies(page)
    
    # Najít na  stránce prvek 'Výukový portál' v menu.
    portal_link = page.get_by_role("link", name="Výukový portál")
    
    # KROK: Kliknout na výukový portal
    portal_link.click()
    
    # Ověřit, že se načte přihlašovací obrazovka.
    expected_url_part = "https://portal.engeto.com/lobby/sign-in"
    expect(page).to_have_url(re.compile(expected_url_part))

    #Stránka obsahuje tlačítko přihlásit se pomocí emailu a hesla.
    login_button = page.get_by_role("button", name="Přihlásit se pomoci e-mailu a hesla")
    expect(login_button).to_be_visible()


#TEST 3
def test_terminy_python_akademie(page: Page):
    """Ověří, že na stránce Python Akademie jsou viditelné nejbližší termíny.
    Naviguje přes hlavní stránku Engeto a sekci 'Akademie s lektorem'.
    """
    #Zobrazit testovanou stránku 
    page.goto("https://engeto.cz/")
    zavri_cookies(page)
    
    #klik na pole_akademie_s_lektorem 
    pole_akademie_s_lektorem = page.get_by_role("link", name="Akademie s lektorem")
    pole_akademie_s_lektorem.click()
    
    #Kliknout na obrázek python_akademie
    python_akademie = page.locator("a[href='https://engeto.cz/python-akademie/']").get_by_role("heading", name="Python Akademie")
    python_akademie.click()
    
    #ověřit viditelnost termínů akademie
    terminy = page.get_by_text("Nejbližší termíny")
    expect(terminy).to_be_in_viewport()