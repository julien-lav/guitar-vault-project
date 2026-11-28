#!/usr/bin/env python3
"""Run the shared repair journey without shop, appointment or photo-upload setup."""
import argparse
from urllib.parse import urlparse
from test_passport_journey import Journey, NAME, SERIAL, PRIVATE_NOTES


class RepairLayoutJourney(Journey):
    def scenario(self, browser):
        with self.step("Prepare the repair participants, workshop and instrument through normal forms"):
            owner = self.add_actor(browser, "owner", "user")
            luthier = self.add_actor(browser, "luthier", "editor")
            self.add_actor(browser, "buyer", "superuser")
            self.add_actor(browser, "administrator", "admin")
            self.goto(luthier, "/workshop")
            for field, value in {"name": "Repair Test Workshop", "location": "Paris",
                                 "contact": "workshop@example.test", "specialties": "Repairs",
                                 "description": "Fictitious repair workshop"}.items():
                luthier.locator("#" + field).fill(value)
            luthier.locator('input[name="published"]').check()
            luthier.locator('main button[type="submit"]').click()
            luthier.get_by_role("link", name="View my public page", exact=True).click()
            workshop_id = urlparse(luthier.url).path.rsplit("/", 1)[1]
            self.goto(owner, "/instruments/new")
            for field, value in {"name": NAME, "brand": "Fender", "year": "1987",
                                 "serialNumber": SERIAL, "notes": PRIVATE_NOTES}.items():
                owner.locator("#" + field).fill(value)
            owner.get_by_role("button", name="Add to my collection", exact=True).click()
            self.goto(owner, "/instruments")
            owner.get_by_role("link", name=NAME, exact=True).click()
            instrument_path = urlparse(owner.url).path
        self.repair_journey(owner, luthier, instrument_path, workshop_id)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--headed", action="store_true")
    parser.add_argument("--browser-executable")
    parser.add_argument("--startup-timeout", type=int, default=180)
    raise SystemExit(RepairLayoutJourney(parser.parse_args()).run())
