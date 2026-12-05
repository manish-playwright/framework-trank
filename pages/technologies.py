from config import BASE_URL


class technologies:
    def __init__ (self, page):
        self.page = page

    #Technologies
        self.Technology = page.locator('(//a[text()="Technologies"])[1]')
    #EcommerceDevelopment
        self.EcomDev = page.locator('//strong[text()="eCommerce Development"]')
    #MangetoDevelopment
        self.MangetoDev = page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
    #Codeigniter
        self.CodeigniterDev = page.locator('//a[contains(@href,"codeigniter-development")]').first
        self.BigCommerce = page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
    #CS-Cart Development
        self.CSCartDev = page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
    #Nop Commerce
        self.NopCom = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
    #LaravelDevelopment
        self.LaravelDev = page.locator('(//a[@href="https://www.tranktechnologies.com/laravel-development"])[1]')
    #DrupalDevelopment
        self.DrupalDev = page.locator('(//a[@href="https://www.tranktechnologies.com/drupal-development"])[1]')
    #JoomlaDevelopment
        self.JoomlaDev = page.locator('(//a[@href="https://www.tranktechnologies.com/joomla-development"])[1]')
    #ExpressJSDevelopment
        self.ExpressJSDev = page.locator('(//a[@href="https://www.tranktechnologies.com/express-js-development"])[1]')
    #OpenCartDevelopment
        self.OpenCartDev = page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
    #WordPressDevelopment
        self.WordPressDev = page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
    #ShopifyDevelopment
        self.ShopifyDev = page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
    #NodeJSDevelopment
        self.NodeJSDev = page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')
    #Woo Commerce
        self.WooCom = page.locator('(//a[@href="https://www.tranktechnologies.com/woocommerce-development"])[1]')
    #Prestashop Development
        self.PrestashopDev = page.locator('(//a[@href="https://www.tranktechnologies.com/prestashop-development"])[1]')
    #Wix Development
        self.WixDev = page.locator('(//a[@href="https://www.tranktechnologies.com/wix-development"])[1]')
    #ReactJS Development
        self.ReactJSDev = page.locator('(//a[@href="https://www.tranktechnologies.com/react-js-development"])[1]')
        self.ecomdev_options = [self.MangetoDev, self.CodeigniterDev, self.BigCommerce, self.CSCartDev, self.NopCom, self.LaravelDev, self.DrupalDev, self.JoomlaDev, self.ExpressJSDev, self.OpenCartDev, self.WordPressDev, self.ShopifyDev, self.NodeJSDev, self.WooCom, self.PrestashopDev, self.WixDev, self.ReactJSDev]
        
    #MobileAppDevelopment
        self.MobAppDev = page.locator('//strong[text()="Mobile App Development"]')
    #ReactActiveMobAppDevelopment
        self.ReactActive = page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]').first
    
    #XamarinMobAppDevelopement
        self.Xamarin = page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')

    #FlutterMobAppDevelopment
        self.Flutter = page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')

    #SwiftMobAppDevelopment
        self.Swift = page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')

    #EnterpriseMobAppDevelopment
        self.Enterprise = page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')

    #KotlinMobAppDevelopment
        self.Kotlin = page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')

    #IonicMobAppDevelopment
        self.Ionic = page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')

    #AppointmentBookingDev
        self.AppointmentBooking = page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')

        self.MobAppDev_options = [self.ReactActive, self.Xamarin, self.Flutter, self.Swift, self.Enterprise, self.Kotlin, self.Ionic, self.AppointmentBooking]

    def ecomdev_options_clicking(self):
            self.page.goto(BASE_URL)
            self.page.wait_for_load_state("domcontentloaded")
            for i in self.ecomdev_options:
                self.Technology.hover()
                self.EcomDev.hover()
                i.click(force=True)
                self.page.wait_for_load_state("domcontentloaded")
                self.page.wait_for_selector
                self.page.go_back()
                self.page.wait_for_load_state("load")

    def MobAppDev_options_clicking(self):
        self.page.goto(BASE_URL)
        self.page.wait_for_load_state("domcontentloaded")
        for i in self.MobAppDev_options:
            self.Technology.hover()
            self.MobAppDev.hover()
            i.click(force=True)
            self.page.wait_for_load_state("domcontentloaded")
            self.page.wait_for_selector
            self.page.go_back()
            self.page.wait_for_load_state("load")




 