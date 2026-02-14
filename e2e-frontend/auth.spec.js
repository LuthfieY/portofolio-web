import { test, expect } from '@playwright/test';

test.describe('Authentication Flows', () => {

    test('TC002: Login with Invalid Credentials', async ({ page }) => {
        await page.goto('/login');

        // Fill invalid credentials
        await page.fill('input[placeholder="Username"]', 'wronguser');
        await page.fill('input[placeholder="••••••••"]', 'wrongpass');
        await page.click('button[type="submit"]');

        // Verify Error Message
        // Selector from Login.jsx: div containing error text
        // "Invalid username or password"
        await expect(page.locator('text=Invalid username or password')).toBeVisible();

        // Verify NOT redirected
        expect(page.url()).not.toContain('/admin');
    });

    test('TC001: Login with Valid Credentials', async ({ page }) => {
        await page.goto('/login');

        const username = process.env.ADMIN_USER;
        const password = process.env.ADMIN_PASS;

        await page.fill('input[placeholder="Username"]', username);
        await page.fill('input[placeholder="••••••••"]', password);
        await page.click('button[type="submit"]');

        // Verify Redirect
        await expect(page).toHaveURL(/\/admin/);
    });

    test('Logout Flow', async ({ page }) => {
        // Pre-condition: Logged in
        await page.goto('/login');

        const username = process.env.ADMIN_USER;
        const password = process.env.ADMIN_PASS;

        await page.fill('input[placeholder="Username"]', username);
        await page.fill('input[placeholder="••••••••"]', password);
        await page.click('button[type="submit"]');
        await expect(page).toHaveURL(/\/admin/);

        // Logout
        await page.click('button:has-text("Logout")');

        // Verify Redirect to Login
        await expect(page).toHaveURL(/\/login/);
    });

});
