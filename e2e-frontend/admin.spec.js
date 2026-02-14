import { test, expect } from '@playwright/test';


test.describe('Admin CRUD Operations', () => {

    test.beforeEach(async ({ page }) => {
        // TC001: Admin Login
        await page.goto('/login');

        // Check if already logged in (redirected to admin) or need to login
        if (await page.url().includes('/admin')) {
            return;
        }

        const username = process.env.ADMIN_USER;
        const password = process.env.ADMIN_PASS;

        await page.fill('input[placeholder="Username"]', username);
        await page.fill('input[placeholder="••••••••"]', password);
        await page.click('button[type="submit"]');

        // Wait for redirect to Admin Dashboard
        await expect(page).toHaveURL(/\/admin/);
        await expect(page.locator('h1:has-text("Manage Projects")')).toBeVisible();
    });

    test('TC007, TC010, TC013: Create, Update, and Delete Project Flow', async ({ page }) => {
        const timestamp = Date.now();
        const projectTitle = `Test Project ${timestamp}`;
        const updatedDesc = `Updated Description ${timestamp}`;

        // --- CREATE PROJECT (TC007) ---
        console.log('Starting Create Project...');
        await page.click('button:has-text("Add Project")');

        // Wait for modal
        await expect(page.locator('h2:has-text("New Project")')).toBeVisible();

        // Fill Form
        // We use specific locators based on the label text proximity or placeholder if available
        // Title (First input)
        await page.locator('div').filter({ hasText: /^Title$/ }).locator('input').fill(projectTitle);

        // Category
        await page.locator('div').filter({ hasText: /^Category$/ }).locator('input').fill('Automated Test');

        // Description
        await page.locator('textarea').fill('This is a test description created by Playwright.');

        // Image Upload
        // Note: We need a real file path. 
        // We created tests/fixtures/test-image.png in previous step.
        const fileInput = page.locator('input[type="file"]');
        await fileInput.setInputFiles('tests/fixtures/test-image.png');

        // Tags
        await page.locator('div').filter({ hasText: /^Tags/ }).locator('input').fill('Playwright, Test');

        // Submit
        await page.click('button:has-text("Create Project")');

        // Verify Creation
        // Modal should close
        await expect(page.locator('h2:has-text("New Project")')).not.toBeVisible();
        // Project card should appear
        // Reloading might be needed if state doesn't update immediately, but Admin.jsx calls fetchProjects() on success.
        await expect(page.locator(`h3:has-text("${projectTitle}")`)).toBeVisible();
        console.log('Project Created Successfully');


        // --- UPDATE PROJECT (TC010) ---
        console.log('Starting Update Project...');
        // Find the project card container
        // Structure: div > div > img ... div > h3
        // We look for the h3 with title, then go up to the common container
        // The container has the Edit button (Edit2 icon)

        // Playwright's locator filtering is powerful here
        const projectCard = page.locator('div').filter({ has: page.locator(`h3:has-text("${projectTitle}")`) });

        // Click Edit Button (title="Edit")
        await projectCard.locator('button[title="Edit"]').click();

        // Wait for modal
        await expect(page.locator('h2:has-text("Edit Project")')).toBeVisible();

        // Update Description
        await page.locator('textarea').fill(updatedDesc);

        // Submit Update
        await page.click('button:has-text("Update Project")');

        // Verify Update
        await expect(page.locator('h2:has-text("Edit Project")')).not.toBeVisible();

        // Check new description in card
        // Note: The description in card is truncated (clamp 3 lines), so checking substring is checking enough
        await expect(projectCard.locator('p')).toContainText('Updated Description');
        console.log('Project Updated Successfully');


        // --- DELETE PROJECT (TC013) ---
        console.log('Starting Delete Project...');

        // Verify Dialog Handler *before* action
        page.once('dialog', async dialog => {
            console.log(`Dialog message: ${dialog.message()}`);
            await dialog.accept();
        });

        // Click Delete Button
        await projectCard.locator('button[title="Delete"]').click();

        // Verify Deletion
        await expect(page.locator(`h3:has-text("${projectTitle}")`)).not.toBeVisible();
        console.log('Project Deleted Successfully');
    });

});
