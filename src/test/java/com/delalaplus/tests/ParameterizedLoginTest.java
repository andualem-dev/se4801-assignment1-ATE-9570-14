package com.delalaplus.tests;

import com.delalaplus.pages.InventoryPage;
import com.delalaplus.pages.LoginPage;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * T6: Parameterized test using values derived from Equivalence Partitioning (EP) and Boundary Value Analysis (BVA).
 * Partitions tested:
 * 1. Valid Input Partition: "standard_user", "secret_sauce" (Valid user equivalence class)
 * 2. Locked Out Partition: "locked_out_user", "secret_sauce" (Locked account equivalence class)
 * 3. Boundary Value Analysis: "standard_user", "" (Empty password boundary condition)
 */
public class ParameterizedLoginTest extends BaseTest {

    @ParameterizedTest
    @CsvSource({
        "standard_user, secret_sauce, VALID",
        "locked_out_user, secret_sauce, LOCKED_OUT",
        "standard_user, '', EMPTY_PASSWORD"
    })
    @DisplayName("T6: Data-Driven Authentication Test - EP & BVA Inputs")
    public void testParameterizedLogin(String username, String password, String expectedCategory) {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.open();

        if ("VALID".equals(expectedCategory)) {
            InventoryPage inventoryPage = loginPage.loginAsValidUser(username, password);
            assertTrue(inventoryPage.isLoaded(), "Valid user should land on inventory page");
        } else if ("LOCKED_OUT".equals(expectedCategory)) {
            loginPage.loginAsInvalidUser(username, password);
            assertTrue(loginPage.isErrorMessageDisplayed(), "Error banner should be displayed for locked out user");
            assertTrue(loginPage.getErrorMessageText().contains("locked out"), "Error message should mention 'locked out'");
        } else if ("EMPTY_PASSWORD".equals(expectedCategory)) {
            loginPage.loginAsInvalidUser(username, password);
            assertTrue(loginPage.isErrorMessageDisplayed(), "Error banner should be displayed for empty password");
            assertTrue(loginPage.getErrorMessageText().contains("Password is required"), "Error message should state 'Password is required'");
        }
    }
}
