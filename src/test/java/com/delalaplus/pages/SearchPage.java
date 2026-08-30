package com.delalaplus.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;

import java.util.List;

/**
 * SearchPage Page Object encapsulating elements and actions on search results.
 */
public class SearchPage extends BasePage {
    private final By resultCardsLocator = By.cssSelector(".card, .product-card, .listing-item, .col-md-3");
    private final By noResultsLocator = By.cssSelector(".no-results, .empty-state, .alert-warning");
    private final By categoryTitleLocator = By.cssSelector("h2, h3, .category-header");

    public SearchPage(WebDriver driver) {
        super(driver);
    }

    public boolean isSearchResultsPageLoaded() {
        return waitForElementPresence(resultCardsLocator) || waitForElementPresence(categoryTitleLocator);
    }

    public int getResultCount() {
        try {
            List<WebElement> cards = driver.findElements(resultCardsLocator);
            return cards.size();
        } catch (Exception e) {
            return 0;
        }
    }

    public boolean hasResults() {
        return getResultCount() > 0;
    }

    public boolean isNoResultsDisplayed() {
        return isElementDisplayed(noResultsLocator) || getResultCount() == 0;
    }
}
