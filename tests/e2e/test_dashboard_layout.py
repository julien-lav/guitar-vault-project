#!/usr/bin/env python3
"""Check dashboard priorities through real repair and appointment forms."""
import argparse
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse
from playwright.sync_api import expect
from test_repair_layout import RepairLayoutJourney


def assert_dashboard_order(page):
    priorities = page.locator('.v-dashboard-priorities').bounding_box()
    stats = page.locator('.v-stats').bounding_box()
    collection = page.locator('.v-dashboard-grid').bounding_box()
    assert priorities['y'] + priorities['height'] <= stats['y'] + 1
    assert stats['y'] + stats['height'] <= collection['y'] + 1
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    if page.viewport_size['width'] <= 1050:
        attention = page.locator('.v-attention-card').bounding_box()
        visits = page.locator('[aria-labelledby="dashboard-visits-title"]').bounding_box()
        assert attention['y'] + attention['height'] <= visits['y'] + 1


class DashboardLayoutJourney(RepairLayoutJourney):
    def repair_journey(self, owner, luthier, instrument_path, workshop_id):
        with self.step('Check the caught-up dashboard in English and French at five widths'):
            for language in ('en', 'fr'):
                self.goto(owner, '/dashboard?lang=' + language)
                expect(owner.locator('.v-attention-card .v-empty-state')).to_be_visible()
                for width in (320, 390, 768, 1024, 1365):
                    owner.set_viewport_size({'width': width, 'height': 950})
                    assert_dashboard_order(owner)
            self.screenshot('owner', 'dashboard-caught-up-fr-desktop.png')

        with self.step('Create a repair quote and a confirmed visit through participant forms'):
            self.goto(owner, instrument_path + '?lang=en')
            owner.get_by_role('link', name='Request a luthier intervention', exact=True).click()
            owner.locator('#luthierId').select_option(workshop_id)
            owner.locator('#kind').select_option('REPAIR')
            owner.locator('#description').fill('Private repair request for dashboard check')
            owner.get_by_role('button', name='Send request', exact=True).click()
            intervention_path = urlparse(owner.url).path
            self.goto(luthier, intervention_path)
            luthier.locator('#intake-notes').fill('Received for inspection')
            luthier.get_by_role('button', name='Record instrument intake', exact=True).click()
            luthier.locator('#quote-amount').fill('150.00')
            luthier.locator('#quote-scope').fill('Inspection and setup, tax included')
            luthier.get_by_role('button', name='Send or revise quote', exact=True).click()
            self.goto(owner, f'/luthiers/{workshop_id}/appointments/new')
            owner.locator('#appointment-title').fill('Dashboard workshop visit')
            owner.locator('#appointment-time').fill((datetime.now(timezone.utc) + timedelta(days=7)).strftime('%Y-%m-%dT10:00'))
            owner.locator('#appointment-zone').fill('Europe/Paris')
            owner.locator('#appointment-message').fill('Bring instrument for setup')
            owner.get_by_role('button', name='Send appointment request', exact=True).click()
            appointment_path = urlparse(owner.url).path
            self.goto(luthier, appointment_path)
            luthier.get_by_role('button', name='Confirm this time', exact=True).click()

        with self.step('Check pending decisions and confirmed visits above the collection in both languages'):
            for language in ('en', 'fr'):
                self.goto(owner, '/dashboard?lang=' + language)
                expect(owner.locator('.v-attention-card .v-empty-state')).to_have_count(0)
                expect(owner.locator(f'.v-task-list a[href="{intervention_path}"]')).to_be_visible()
                expect(owner.locator(f'.v-visit-list a[href="{appointment_path}"]')).to_be_visible()
                expect(owner.locator('.v-visit-list')).to_contain_text('Europe/Paris')
                for width in (320, 390, 768, 1024, 1365):
                    owner.set_viewport_size({'width': width, 'height': 950})
                    assert_dashboard_order(owner)
                    if width in (390, 1365):
                        self.screenshot('owner', f'dashboard-pending-{language}-{width}.png')
            self.goto(owner, '/dashboard?lang=en')
            action = owner.locator(f'.v-task-list a[href="{intervention_path}"]')
            action.focus()
            action.press('Enter')
            expect(owner).to_have_url(self.base_url + intervention_path)
            owner.get_by_role('button', name='Approve this quote', exact=True).click()
            self.goto(owner, '/dashboard')
            expect(owner.locator(f'.v-task-list a[href="{intervention_path}"]')).to_have_count(0)
            expect(owner.locator('.v-attention-card .v-empty-state')).to_be_visible()
            expect(owner.locator('.v-visit-list')).to_contain_text('Dashboard workshop visit')
            self.goto(self.pages['buyer'], '/dashboard')
            expect(self.pages['buyer'].locator('.v-dashboard-priorities')).not_to_contain_text('Dashboard workshop visit')

        with self.step('Check dashboard order and visit navigation without JavaScript'):
            context = owner.context.browser.new_context(base_url=self.base_url, java_script_enabled=False,
                                                        viewport={'width': 390, 'height': 844})
            try:
                context.route('**/*', lambda route: route.continue_() if urlparse(route.request.url).netloc == urlparse(self.base_url).netloc else route.abort())
                context.add_cookies(owner.context.cookies())
                page = context.new_page()
                self.goto(page, '/dashboard?lang=en')
                assert_dashboard_order(page)
                page.locator(f'.v-visit-list a[href="{appointment_path}"]').click()
                expect(page).to_have_url(self.base_url + appointment_path)
            finally:
                context.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('--headed', action='store_true')
    parser.add_argument('--browser-executable')
    parser.add_argument('--startup-timeout', type=int, default=180)
    raise SystemExit(DashboardLayoutJourney(parser.parse_args()).run())
