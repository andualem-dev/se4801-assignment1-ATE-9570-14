package com.delalaplus.tests;

import com.delalaplus.pages.LoginPage;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * T1: Navigation smoke test that proves SauceDemo loaded successfully.
 */
public class SmokeTest extends BaseTest {

    @Test
    @DisplayName("T1: Navigation Smoke Test - Verify SauceDemo loads correctly")
    public void testNavigationSmoke() {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.open();

        // Assertion 1: Verify page title
        assertEquals("Swag Labs", loginPage.getPageTitle(), "Page title should equal 'Swag Labs'");

        // Assertion 2: Verify login page elements are visible
        assertTrue(loginPage.isLoaded(), "LoginPage logo header should be visible");
    }
}
