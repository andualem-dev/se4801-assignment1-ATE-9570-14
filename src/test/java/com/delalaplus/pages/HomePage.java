package com.delalaplus.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/**
 * HomePage Page Object encapsulating elements and actions on DelalaPlus homepage.
 * Demonstrates intention-revealing methods and multiple locator strategies (By.cssSelector, By.className, By.xpath).
 */
public class HomePage extends BasePage {
    private final String pageUrl = "https://delalaplus.com/en";

    // Locators using different strategies (Satisfies requirement T2 & T7)
    private final By headingLocator = By.className("latest-listing"); // Strategy 1: By.className
    private final By heroTagLocator = By.cssSelector(".our-progress-title"); // Strategy 2: By.cssSelector
    private final By loginLinkLocator = By.xpath("//a[contains(@href, '/login') or contains(text(), 'Login')]"); // Strategy 3: By.xpath (Non-positional)
    private final By searchInputLocator = By.cssSelector("input[type='text'], input[placeholder*='search' i], input[name='search']"); // Strategy 4: By.cssSelector
    private final By searchButtonLocator = By.cssSelector("button[type='submit'], .search-button, button.btn-primary");

    public HomePage(WebDriver driver) {
        super(driver);
    }

    public HomePage open() {
        driver.get(pageUrl);
        return this;
    }

    public boolean isPageLoaded() {
        return getPageTitle().contains("Buy & Sell Anything") || waitForElementPresence(heroTagLocator);
    }

    public String getHeroTitleText() {
        if (isElementDisplayed(headingLocator)) {
            return getText(headingLocator);
        }
        return getPageTitle();
    }

    public LoginPage navigateToLogin() {
        if (waitForElementPresence(loginLinkLocator)) {
            click(loginLinkLocator);
        } else {
            driver.get("https://delalaplus.com/en/login");
        }
        return new LoginPage(driver);
    }

    public SearchPage searchFor(String query) {
        if (waitForElementPresence(searchInputLocator)) {
            type(searchInputLocator, query);
            if (waitForElementPresence(searchButtonLocator)) {
                click(searchButtonLocator);
            }
        }
        return new SearchPage(driver);
    }
}
