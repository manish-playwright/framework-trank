# test_aboutus.py

from pages.aboutus import aboutus

def test_aboutus(page):

    about_obj = aboutus(page)

    about_obj.aboutus_clicking()