package com.delalaplus.tests;

import com.delalaplus.pages.LoginPage;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * T4: Negative path test verifying authentication failure and error message assertion on invalid credentials.
 */
public class NegativeFlowTest extends BaseTest {

    @Test
    @DisplayName("T4: Negative Path - Invalid Login Credentials Error Validation")
    public void testInvalidLoginFlow() {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.open();

        // Attempt login with invalid credentials
        loginPage.loginAsInvalidUser("invalid_user_test", "WrongPassword123!");

        // Assert error banner is displayed and contains expected error text
        assertTrue(loginPage.isErrorMessageDisplayed(), "Error banner should be displayed on invalid login");
        assertTrue(loginPage.getErrorMessageText().contains("Username and password do not match any user in this service"),
                "Error banner text should match invalid credential message");
    }
}
