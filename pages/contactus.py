class contactus:

    def __init__(self, page):

        self.page = page

        # Contact Us
        self.ContactUs = page.locator('a[href="https://www.tranktechnologies.com/contact-us"]').first

        self.Name = page.locator('(//input[@name="name"])[2]')
        self.Email = page.locator('(//input[@name="email"])[2]')
        self.Phone = page.locator('(//input[@name="phone"])[2]')
        self.Company = page.locator('(//input[@name="company"])[2]')
        self.Message = page.locator('(//textarea[@name="message"])[2]')
        self.Service = page.locator('(//select[@name="service"])[2]')

    def contactus_clicking(self):

        self.ContactUs.click()

        self.page.wait_for_load_state("load")

        print(self.page.title())