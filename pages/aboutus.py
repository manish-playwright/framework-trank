class aboutus:

    def __init__(self, page):

        self.page = page

        # About Us
        self.AboutUs = page.locator('a[href="https://www.tranktechnologies.com/about"]').first

    def aboutus_clicking(self):

        self.AboutUs.click()

        self.page.wait_for_load_state("load")

        print(self.page.title())