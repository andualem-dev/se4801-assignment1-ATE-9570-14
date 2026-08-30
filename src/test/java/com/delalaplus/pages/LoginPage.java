package com.delalaplus.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/**
 * LoginPage Page Object encapsulating SauceDemo login operations and assertions.
 * Satisfies assignment requirements T2 (multiple locator strategies), T4 (negative path testing), and T7 (POM).
 */
public class LoginPage extends BasePage {
    private final String url = "https://www.saucedemo.com";

    // Locators demonstrating multiple strategies (T2 & T7)
    private final By usernameInput = By.id("user-name"); // Strategy 1: By.id
    private final By passwordInput = By.cssSelector("input[data-test='password']"); // Strategy 2: By.cssSelector
    private final By loginButton = By.xpath("//input[@id='login-button']"); // Strategy 3: By.xpath (non-positional)
    private final By errorBanner = By.cssSelector("h3[data-test='error']"); // Strategy 4: By.cssSelector
    private final By logoHeader = By.className("login_logo"); // Strategy 5: By.className

    public LoginPage(WebDriver driver) {
        super(driver);
    }

    public LoginPage open() {
        driver.get(url);
        return this;
    }

    public boolean isLoaded() {
        return isElementDisplayed(logoHeader) || getPageTitle().contains("Swag Labs");
    }

    public LoginPage enterUsername(String username) {
        type(usernameInput, username);
        return this;
    }

    public LoginPage enterPassword(String password) {
        type(passwordInput, password);
        return this;
    }

    public void clickLogin() {
        click(loginButton);
    }

    public InventoryPage loginAsValidUser(String username, String password) {
        enterUsername(username);
        enterPassword(password);
        clickLogin();
        return new InventoryPage(driver);
    }

    public LoginPage loginAsInvalidUser(String username, String password) {
        enterUsername(username);
        enterPassword(password);
        clickLogin();
        return this;
    }

    public boolean isErrorMessageDisplayed() {
        return isElementDisplayed(errorBanner);
    }

    public String getErrorMessageText() {
        return getText(errorBanner);
    }
}
