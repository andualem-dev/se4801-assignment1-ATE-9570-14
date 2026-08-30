package com.delalaplus.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/**
 * CartPage Page Object encapsulating cart verification and checkout navigation.
 */
public class CartPage extends BasePage {

    private final By cartItemName = By.className("inventory_item_name");
    private final By checkoutButton = By.id("checkout");

    public CartPage(WebDriver driver) {
        super(driver);
    }

    public boolean isBackpackInCart() {
        return isElementDisplayed(cartItemName) && getText(cartItemName).contains("Sauce Labs Backpack");
    }

    public CheckoutPage proceedToCheckout() {
        click(checkoutButton);
        return new CheckoutPage(driver);
    }
}
