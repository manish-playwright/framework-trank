class blog:

    def __init__(self, page):

        self.page = page

        # Blog
        self.Blog = page.locator('(//a[text()="Blog"])[1]')

        # Categories

        self.AppDev = page.locator("//a[contains(@href, '/blog/category/app-development')]").first

        self.ArtificialIntelligence = page.locator("//a[contains(@href, '/blog/category/artificial-intelligence')]").first

        self.ContentMarketing = page.locator("//a[contains(@href, '/blog/category/content-marketing')]").first

        self.CRMDevelopment = page.locator("//a[contains(@href, '/blog/category/crm-development')]").first

        self.DigitalMarketing = page.locator("//a[contains(@href, '/blog/category/digital-marketing')]").first

        self.EcommerceDevelopment = page.locator("//a[contains(@href, '/blog/category/ecommerce-development')]").first

        self.EmailMarketing = page.locator("//a[contains(@href, '/blog/category/email-marketing')]").first

        self.GraphicDesign = page.locator("//a[contains(@href, '/blog/category/graphic-design')]").first

        self.SoftwareDevelopment = page.locator("//a[contains(@href, '/blog/category/software-development')]").first

        self.UIUX = page.locator("//a[contains(@href, '/blog/category/ui-ux-design')]").first

        self.WebDevelopment = page.locator("//a[contains(@href, '/blog/category/web-development')]").first

        self.blog_options = [

            self.AppDev,
            self.ArtificialIntelligence,
            self.ContentMarketing,
            self.CRMDevelopment,
            self.DigitalMarketing,
            self.EcommerceDevelopment,
            self.EmailMarketing,
            self.GraphicDesign,
            self.SoftwareDevelopment,
            self.UIUX,
            self.WebDevelopment
        ]

    def blog_options_clicking(self):

        for i in self.blog_options:

            self.Blog.click()

            self.page.wait_for_load_state("load")

            i.click()

            self.page.wait_for_load_state("load")

            print(self.page.title())

            self.page.go_back()