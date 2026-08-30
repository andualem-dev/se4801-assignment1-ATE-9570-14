package com.delalaplus.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/**
 * InventoryPage Page Object encapsulating products list, cart actions, and sorting.
 */
public class InventoryPage extends BasePage {

    // Locators
    private final By pageTitle = By.className("title");
    private final By addToCartBackpackBtn = By.id("add-to-cart-sauce-labs-backpack");
    private final By cartBadge = By.className("shopping_cart_badge");
    private final By cartLink = By.className("shopping_cart_link");
    private final By sortSelect = By.className("product_sort_container");

    public InventoryPage(WebDriver driver) {
        super(driver);
    }

    public boolean isLoaded() {
        return isElementDisplayed(pageTitle) && getText(pageTitle).equalsIgnoreCase("Products");
    }

    public InventoryPage addBackpackToCart() {
        click(addToCartBackpackBtn);
        return this;
    }

    public String getCartBadgeCount() {
        return getText(cartBadge);
    }

    public CartPage goToCart() {
        click(cartLink);
        return new CartPage(driver);
    }
}
