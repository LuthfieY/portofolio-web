import { test, expect } from '@playwright/test';

test.describe('TC019 - Public Pages Responsiveness', () => {

    const pagesToCheck = ['/', '/about', '/projects'];

    for (const path of pagesToCheck) {
        test(`Page ${path} renders correctly on Desktop`, async ({ page }) => {
            await page.setViewportSize({ width: 1280, height: 720 });
            await page.goto(path);

            // Basic assertion: Page content exists and no critical errors
            // Checking for common structure usually found in main element
            await expect(page.locator('main, #root, body')).toBeVisible();

            // Check title is not empty
            const title = await page.title();
            expect(title.length).toBeGreaterThan(0);
        });

        test(`Page ${path} renders correctly on Mobile`, async ({ page }) => {
            await page.setViewportSize({ width: 375, height: 667 });
            await page.goto(path);

            await expect(page.locator('main, #root, body')).toBeVisible();
        });
    }

});
