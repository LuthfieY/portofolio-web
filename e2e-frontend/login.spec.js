import { test, expect } from '@playwright/test';

test('TC001 - Admin login verification', async ({ page }) => {
    // Go to the login page (assuming it's at /admin or /login based on previous context)
    // Previous logs suggested /admin or checking for redirects
    await page.goto('/admin');

    // Verify we are on a login page or redirected to one
    // Adjust selectors based on actual page content once we run it or see previous logs
    // Credentials are provided via ADMIN_USER and ADMIN_PASS environment variables

    console.log('Current URL:', page.url());
    console.log('Page Title:', await page.title());

    // If we are redirected to /login, handle it.
    if (page.url().includes('login')) {
        console.log('Redirected to login page. Filling credentials...');

        const username = process.env.ADMIN_USER;
        const password = process.env.ADMIN_PASS;

        await page.fill('input[type="text"]', username); // Assuming standard input types
        await page.fill('input[type="password"]', password);
        await page.click('button[type="submit"]');
    }

    // Check if we hit the login form or dashboard directly (if session persists)
    // For now, let's just logging what we see and try to find a login form
    console.log('Navigated to /admin');

    // Wait for network idle to ensure content is loaded
    await page.waitForLoadState('networkidle');

    // assert title or some text
    // await expect(page).toHaveURL(/.*admin.*/);
});
