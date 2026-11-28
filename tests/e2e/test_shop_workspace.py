#!/usr/bin/env python3
"""Check inventory-first shop management through normal forms."""
import argparse
from urllib.parse import urlparse
from playwright.sync_api import expect
from test_passport_journey import Journey


def assert_inventory_first(page):
    inventory = page.locator('#shop-inventory').bounding_box()
    settings = page.locator('#shop-settings').bounding_box()
    assert inventory['y'] + inventory['height'] <= settings['y'] + 1
    assert not page.locator('#shop-settings').evaluate('el => el.open')
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')


class ShopWorkspaceJourney(Journey):
    def scenario(self, browser):
        with self.step('Create a draft shop with its setup form expanded'):
            owner = self.add_actor(browser, 'owner', 'user')
            outsider = self.add_actor(browser, 'outsider', 'superuser')
            self.goto(owner, '/my-shop')
            assert owner.locator('#shop-settings').evaluate('el => el.open')
            expect(owner.locator('#shop-inventory')).to_have_count(0)
            for field, value in {'name': 'Inventory Vintage Shop', 'location': 'Paris',
                                 'description': 'Fictitious shop for workspace checks',
                                 'contact': 'shop@example.test', 'hours': 'By appointment'}.items():
                owner.locator('#shop-' + field).fill(value)
            owner.get_by_role('button', name='Save shop', exact=True).click()
            expect(owner.locator('.v-stock-empty')).to_be_visible()
            expect(owner.locator('#shop-inventory .notice')).to_contain_text('Your shop is a draft')
            assert_inventory_first(owner)

        with self.step('Add available, reserved and sold inventory with separate publication states'):
            for title, stock, price, published in [
                ('Available Stratocaster', 'AVAILABLE', '4995.50', True),
                ('Reserved vintage instrument with a long descriptive showroom title', 'RESERVED', '999999999.99', False),
                ('Sold Les Paul', 'SOLD', '3200.00', True),
            ]:
                owner.get_by_role('link', name='Add or edit a shop instrument', exact=True).click()
                for field, value in {'title': title, 'brand': 'Fender', 'year': '1987',
                                     'description': 'Sale description for this instrument', 'price': price}.items():
                    owner.locator('#listing-' + field).fill(value)
                owner.locator('#listing-stock').select_option(stock)
                owner.locator('input[name="published"]').set_checked(published)
                owner.get_by_role('button', name='Save listing', exact=True).click()
            expect(owner.locator('.v-stock-row')).to_have_count(3)
            expect(owner.locator('.v-stock-row').filter(has_text='Reserved vintage')).to_contain_text('Draft')
            expect(owner.locator('.v-stock-row').filter(has_text='Sold Les Paul')).to_contain_text('Sold')

        with self.step('Check inventory-first layout in both languages at five viewport widths'):
            for language in ('en', 'fr'):
                self.goto(owner, '/my-shop?lang=' + language)
                for width in (320, 390, 768, 1024, 1365):
                    owner.set_viewport_size({'width': width, 'height': 950})
                    assert_inventory_first(owner)
                    expect(owner.locator('.v-stock-row .v-stock-price')).to_have_count(3)
                    if width in (390, 1365):
                        self.screenshot('owner', f'shop-inventory-{language}-{width}.png')
            self.goto(outsider, '/my-shop')
            expect(outsider.locator('#shop-inventory')).to_have_count(0)
            expect(outsider.locator('main')).not_to_contain_text('Available Stratocaster')

        with self.step('Use keyboard-accessible listing actions and save a revised stock price'):
            self.goto(owner, '/my-shop?lang=en')
            edit = owner.get_by_role('link', name='Edit listing: Available Stratocaster', exact=True)
            edit.focus()
            edit.press('Enter')
            expect(owner.locator('#listing-price')).to_have_value('4995.50')
            owner.locator('#listing-price').fill('4800.00')
            owner.locator('#listing-stock').select_option('RESERVED')
            owner.get_by_role('button', name='Save listing', exact=True).click()
            row = owner.locator('.v-stock-row').filter(has_text='Available Stratocaster')
            expect(row).to_contain_text('4800.00 EUR')
            expect(row).to_contain_text('Reserved')
            assert_inventory_first(owner)

        with self.step('Expand settings with the keyboard and keep invalid profile submissions editable'):
            toggle = owner.locator('#shop-settings > summary')
            toggle.focus()
            toggle.press('Enter')
            expect(owner.locator('#shop-name')).to_be_visible()
            owner.locator('#shop-name').fill(' ')
            owner.get_by_role('button', name='Save shop', exact=True).click()
            expect(owner.locator('[role="alert"]')).to_be_visible()
            assert owner.locator('#shop-settings').evaluate('el => el.open')
            expect(owner.locator('#shop-contact')).to_have_value('shop@example.test')
            owner.locator('#shop-name').fill('Inventory Vintage Shop')
            owner.locator('#shop-settings input[name="published"]').check()
            owner.get_by_role('button', name='Save shop', exact=True).click()
            assert_inventory_first(owner)
            expect(owner.locator('.v-shop-identity')).to_contain_text('Published')
            owner.get_by_role('link', name='View public shop', exact=True).click()
            expect(owner.locator('main')).to_contain_text('Available Stratocaster')
            expect(owner.locator('main')).not_to_contain_text('Sold Les Paul')
            expect(owner.locator('main')).not_to_contain_text('Reserved vintage instrument')

        with self.step('Edit shop settings without JavaScript while inventory remains first'):
            context = browser.new_context(base_url=self.base_url, java_script_enabled=False,
                                          viewport={'width': 390, 'height': 844})
            try:
                context.route('**/*', lambda route: route.continue_() if urlparse(route.request.url).netloc == urlparse(self.base_url).netloc else route.abort())
                context.add_cookies(owner.context.cookies())
                page = context.new_page()
                self.goto(page, '/my-shop?lang=en')
                assert_inventory_first(page)
                page.locator('#shop-settings > summary').click()
                page.locator('#shop-hours').fill('Tuesday to Saturday, by appointment')
                page.get_by_role('button', name='Save shop', exact=True).click()
                assert_inventory_first(page)
                page.locator('#shop-settings > summary').click()
                expect(page.locator('#shop-hours')).to_have_value('Tuesday to Saturday, by appointment')
            finally:
                context.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('--headed', action='store_true')
    parser.add_argument('--browser-executable')
    parser.add_argument('--startup-timeout', type=int, default=300)
    raise SystemExit(ShopWorkspaceJourney(parser.parse_args()).run())
