import { test, expect } from '@playwright/test';

test.describe('VWO login', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('https://app.vwo.com/');
  });

  test('shows invalid login error for incorrect credentials', async ({ page }) => {
    const emailInput = page.locator('#login-username');
    const passwordInput = page.locator('#login-password');

    await emailInput.fill('vinodhmd');
    await passwordInput.fill('password');
    await page.locator('#js-login-btn').click();
    await expect(page.getByText('Your email, password, IP address or location did not match')).toBeVisible();
  });

  test('loads the core login form elements', async ({ page }) => {
    await expect(page.locator('#login-username')).toBeVisible();
    await expect(page.locator('#login-password')).toBeVisible();
    await expect(page.locator('#js-login-btn')).toBeVisible();
    await expect(page.getByRole('button', { name: 'Forgot Password?' })).toBeVisible();
  });

  test('toggles password visibility', async ({ page }) => {
    const passwordInput = page.locator('#login-password');
    await passwordInput.fill('password');

    await expect(passwordInput).toHaveAttribute('type', 'password');

    await page.getByRole('button', { name: 'Toggle password visibility' }).click();
    await expect(passwordInput).toHaveAttribute('type', 'text');

    await page.getByRole('button', { name: 'Toggle password visibility' }).click();
    await expect(passwordInput).toHaveAttribute('type', 'password');
  });

  test('shows alternate sign-in options', async ({ page }) => {
    await expect(page.getByRole('button', { name: 'Sign in with Google' })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Sign in using SSO' })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Sign in with Passkey' })).toBeVisible();
  });
});
