from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

urls = [
    "https://www.google.com",
    "https://www.google.com/search?q=mario&oq=mario&gs_lcrp=EgZjaHJvbWUqBwgAEAAYjwIyBwgAEAAYjwIyCggBEC4YsQMYgAQyBwgCEC4YgAQyEAgDEC4YgwEYsQMYgAQYigUyBwgEEC4YgAQyDQgFEC4YgwEYsQMYgAQyBwgGEC4YgAQyBwgHEAAYgAQyCQgIEAAYChiABDIHCAkQLhiABNIBCjgwNTExajBqMTWoAgiwAgHxBb8SijyBUfTc8QW_Eoo8gVH03A&sourceid=chrome&ie=UTF-8",
    "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "https://wiki.teamfortress.com/wiki/Main_Page/ru",
    "https://freddy-fazbears-pizza.fandom.com/wiki/Five_Nights_at_Freddy%27s_Wiki",
    "https://www.youtube.com/watch?v=nIuJVtXYEHU",
    "https://yokai.com/?srsltid=AfmBOopffOx37J3A4CDY6SgaWFH9McNkPXYKpLctIDCMfKMbkVPFGGEE",
    "https://www.kinopoisk.ru/film/258941/?utm_referrer=www.google.com",
    "https://vk.com/genshinimpact",
    "https://www.google.com/search?gs_ssp=eJzj4tLP1TewLDPLLkg3YPTizM3MS00uSkwrAQBSzwd0&q=minecraft&oq=mi&gs_lcrp=EgZjaHJvbWUqCggBEC4YsQMYgAQyBggAEEUYOTIKCAEQLhixAxiABDIQCAIQLhjHARixAxjRAxiABDIKCAMQABixAxiABDIKCAQQABixAxiABDIKCAUQABixAxiABDIKCAYQABixAxiABDIKCAcQABixAxiABDIHCAgQABiABDIHCAkQABiPAtIBCjMzNDIyajBqMTWoAgiwAgHxBbHcRkEzY71B8QWx3EZBM2O9QQ&sourceid=chrome&ie=UTF-8"
]

driver = webdriver.Chrome()
for url in urls:
    try:
        driver.get(url)
        sleep(5)
    except Exception as e:
        print(f"Error loading {url}: {e}")
        continue
driver.quit()