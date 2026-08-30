package com.delalaplus.tests;

import com.delalaplus.pages.CartPage;
import com.delalaplus.pages.CheckoutPage;
import com.delalaplus.pages.InventoryPage;
import com.delalaplus.pages.LoginPage;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * T3: Main positive path end-to-end user flow with meaningful assertions:
 * Login -> Add Item to Cart -> Checkout -> Complete Order.
 */
public class PositiveFlowTest extends BaseTest {

    @Test
    @DisplayName("T3: Positive Path - End-to-End E-Commerce Checkout Flow")
    public void testPositiveCheckoutFlow() {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.open();

        // 1. Login with valid credentials
        InventoryPage inventoryPage = loginPage.loginAsValidUser("standard_user", "secret_sauce");
        assertTrue(inventoryPage.isLoaded(), "Inventory page should be loaded after valid login");

        // 2. Add product to cart & verify badge count
        inventoryPage.addBackpackToCart();
        assertEquals("1", inventoryPage.getCartBadgeCount(), "Shopping cart badge count should equal '1'");

        // 3. Navigate to Cart & verify item
        CartPage cartPage = inventoryPage.goToCart();
        assertTrue(cartPage.isBackpackInCart(), "Sauce Labs Backpack should be present in cart");

        // 4. Proceed to Checkout, enter details, and finish order
        CheckoutPage checkoutPage = cartPage.proceedToCheckout();
        checkoutPage.fillInformation("Andualem", "Yaregal", "1000")
                    .clickContinue()
                    .clickFinish();

        // 5. Assert confirmation header
        assertTrue(checkoutPage.isOrderComplete(), "Order completion header 'Thank you for your order!' should be displayed");
    }
}
