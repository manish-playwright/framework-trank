# test_contactus.py

from pages.contactus import contactus

def test_contactus(page):

    contact_obj = contactus(page)

    contact_obj.contactus_clicking()