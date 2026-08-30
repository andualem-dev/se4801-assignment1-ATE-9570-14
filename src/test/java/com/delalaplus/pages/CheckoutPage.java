package com.delalaplus.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/**
 * CheckoutPage Page Object encapsulating checkout form submission and order confirmation.
 */
public class CheckoutPage extends BasePage {

    private final By firstNameInput = By.id("first-name");
    private final By lastNameInput = By.id("last-name");
    private final By postalCodeInput = By.id("postal-code");
    private final By continueBtn = By.id("continue");
    private final By finishBtn = By.id("finish");
    private final By completeHeader = By.className("complete-header");

    public CheckoutPage(WebDriver driver) {
        super(driver);
    }

    public CheckoutPage fillInformation(String firstName, String lastName, String postalCode) {
        type(firstNameInput, firstName);
        type(lastNameInput, lastName);
        type(postalCodeInput, postalCode);
        return this;
    }

    public CheckoutPage clickContinue() {
        click(continueBtn);
        return this;
    }

    public CheckoutPage clickFinish() {
        click(finishBtn);
        return this;
    }

    public String getConfirmationHeader() {
        return getText(completeHeader);
    }

    public boolean isOrderComplete() {
        return isElementDisplayed(completeHeader) && getConfirmationHeader().contains("Thank you for your order!");
    }
}
