#!/usr/bin/env python3
"""Check listing priorities in real browsers using normal forms and a disposable app."""
import argparse
import re
from urllib.parse import urlparse
from playwright.sync_api import expect
from test_passport_journey import Journey, sample_png


NAME = "Responsive listing Stratocaster"


def assert_listing_layout(page):
    """Check visible hierarchy, a single price, and no horizontal page overflow."""
    expect(page.locator(".v-asking-price")).to_have_count(1)
    expect(page.locator(".v-asking-price")).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "Listing overflows viewport"
    boxes = {name: page.locator(selector).bounding_box() for name, selector in {
        "heading": ".v-sale-heading", "offer": ".v-sale-offer", "image": ".v-sale-image",
        "contact": ".v-sale-contact", "description": ".v-sale-description",
    }.items()}
    assert all(boxes.values()), "A listing section has no visible layout box"
    if page.viewport_size["width"] <= 1050:
        for first, second in zip(["heading", "offer", "image", "contact"], ["offer", "image", "contact", "description"]):
            assert boxes[first]["y"] + boxes[first]["height"] <= boxes[second]["y"] + 1, f"{first} should precede {second}"
    else:
        assert boxes["image"]["x"] + boxes["image"]["width"] <= boxes["offer"]["x"] + 1, "Desktop offer should sit beside the photo"
        assert boxes["offer"]["y"] < boxes["description"]["y"], "Desktop price should precede the description"


class ListingLayoutJourney(Journey):
    def scenario(self, browser):
        with self.step("Publish a priced listing with a public photo through the shop forms"):
            owner = self.add_actor(browser, "owner", "user")
            guest = self.add_actor(browser, "anonymous")
            self.goto(owner, "/my-shop")
            for field, value in {"name": "Responsive Vintage Shop", "location": "Paris",
                                 "description": "Fictitious showroom for layout checks", "contact": "shop@example.test",
                                 "hours": "By appointment"}.items():
                owner.locator("#shop-" + field).fill(value)
            owner.locator('input[name="published"]').check()
            owner.get_by_role("button", name="Save shop", exact=True).click()
            owner.get_by_role("link", name="Add or edit a shop instrument", exact=True).click()
            for field, value in {"title": NAME, "brand": "Fender", "year": "1987",
                                 "description": "Public sale description, after the shop contact actions.", "price": "4995.50"}.items():
                owner.locator("#listing-" + field).fill(value)
            owner.locator("#listing-photo").set_input_files({"name": "listing.png", "mimeType": "image/png", "buffer": sample_png()})
            owner.locator('input[name="published"]').check()
            owner.get_by_role("button", name="Save listing", exact=True).click()
            owner.get_by_role("link", name="View public shop", exact=True).click()
            owner.get_by_role("link", name=re.compile(re.escape(NAME))).click()
            listing_path = urlparse(owner.url).path
            listing_id = listing_path.rsplit("/", 1)[1]

        with self.step("Verify price-first mobile layout and desktop columns in English and French"):
            for language in ("en", "fr"):
                self.goto(guest, listing_path + "?lang=" + language)
                for width in (320, 390, 768, 1024, 1365):
                    guest.set_viewport_size({"width": width, "height": 844})
                    assert_listing_layout(guest)
                    expect(guest.locator(".v-asking-price")).to_have_text("4995.50 EUR")
                    expect(guest.locator(".v-sale-actions a")).to_have_count(2)
                    if width in (390, 1365):
                        self.screenshot("anonymous", f"listing-{language}-{width}.png")

        with self.step("Verify keyboard access and the enquiry and appointment destinations"):
            self.goto(guest, listing_path + "?lang=en")
            guest.set_viewport_size({"width": 390, "height": 844})
            enquiry = guest.get_by_role("link", name="Ask about this instrument", exact=True)
            booking = guest.get_by_role("link", name="Request a shop appointment", exact=True)
            enquiry.focus()
            enquiry.press("Tab")
            expect(booking).to_be_focused()
            enquiry.click()
            expect(guest).to_have_url(self.base_url + "/login")
            self.goto(guest, listing_path)
            booking.click()
            expect(guest).to_have_url(self.base_url + "/login")

        with self.step("Verify the same mobile priorities without JavaScript"):
            context = browser.new_context(base_url=self.base_url, java_script_enabled=False, viewport={"width": 390, "height": 844})
            try:
                context.route("**/*", lambda route: route.continue_() if urlparse(route.request.url).netloc == urlparse(self.base_url).netloc else route.abort())
                page = context.new_page()
                self.goto(page, listing_path + "?lang=fr")
                assert_listing_layout(page)
                expect(page.locator(".v-sale-actions a")).to_have_count(2)
            finally:
                context.close()

        with self.step("Check reserved stock, a long price and the no-photo layout on narrow screens"):
            self.goto(owner, f"/my-shop/listings/{listing_id}/edit?lang=en")
            owner.locator("#listing-price").fill("999999999.99")
            owner.locator("#listing-currency").select_option("CHF")
            owner.locator("#listing-stock").select_option("RESERVED")
            owner.locator('input[name="removePhoto"]').check()
            owner.get_by_role("button", name="Save listing", exact=True).click()
            self.goto(guest, listing_path + "?lang=fr")
            for width in (320, 390, 1024, 1365):
                guest.set_viewport_size({"width": width, "height": 844})
                assert_listing_layout(guest)
            expect(guest.locator(".v-sale-offer .badge")).to_have_text("Réservé")
            expect(guest.locator(".v-asking-price")).to_have_text("999999999.99 CHF")
            expect(guest.locator(".v-sale-image img")).to_have_count(0)
            guest.set_viewport_size({"width": 390, "height": 844})
            self.screenshot("anonymous", "listing-reserved-no-photo-fr-390.png")

        with self.step("Check that sold listings retain their price and hide enquiry and booking actions"):
            self.goto(owner, f"/my-shop/listings/{listing_id}/edit?lang=en")
            owner.locator("#listing-stock").select_option("SOLD")
            owner.get_by_role("button", name="Save listing", exact=True).click()
            self.goto(guest, listing_path + "?lang=en")
            assert_listing_layout(guest)
            expect(guest.locator(".v-sale-offer .badge")).to_have_text("Sold")
            expect(guest.locator(".v-sale-actions a")).to_have_count(0)
            assert not self.browser_errors, "Browser errors: " + "; ".join(self.browser_errors)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--headed", action="store_true")
    parser.add_argument("--browser-executable")
    parser.add_argument("--startup-timeout", type=int, default=180)
    raise SystemExit(ListingLayoutJourney(parser.parse_args()).run())
