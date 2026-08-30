# Selenium End-to-End Testing Suite

**Student Name:** Andualem Yaregal  
**Student ID:** ATE/9570/14  
**Course:** Software Testing and Validation  
**Target Website:** Swag Labs / SauceDemo (https://www.saucedemo.com)  
**GitHub Repository:** https://github.com/andualem-dev/selenium-e2e-testing  

---

## Project Overview
This repository contains an automated end-to-end (E2E) testing suite built using **Java 17**, **Maven**, **JUnit 5**, and **Selenium 4** targeting the SauceDemo e-commerce application (`https://www.saucedemo.com`).

### Test Coverage (Requirements T1 - T8)
- **T1 Navigation Smoke Test:** `SmokeTest.java` verifies page navigation and title assertion (`Swag Labs`).
- **T2 Locator Strategies:** Demonstrates `By.id`, `By.className`, `By.cssSelector`, and non-positional `By.xpath` across Page Objects.
- **T3 Positive User Flow:** `PositiveFlowTest.java` automates full checkout workflow end-to-end and asserts `"Thank you for your order!"`.
- **T4 Negative Path:** `NegativeFlowTest.java` tests invalid credential login and asserts error banner message.
- **T5 Explicit Wait Strategy:** Implements `WebDriverWait` with `ExpectedConditions` in `BasePage.java`. **Strictly 0 `Thread.sleep` calls.**
- **T6 Parameterized Data-Driven Test:** `ParameterizedLoginTest.java` runs `@ParameterizedTest` with EP & BVA inputs (`standard_user`, `locked_out_user`, empty password).
- **T7 Page Object Model (POM):** Encapsulates elements & intention-revealing methods in `BasePage`, `LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`.
- **T8 Test Lifecycle:** `@BeforeEach` configures fresh headless Chrome driver; `@AfterEach` quits browser. Fully runnable via `mvn test`.

---

## How to Run Tests

### Prerequisites
- JDK 17 or later
- Apache Maven 3.8+
- Google Chrome browser installed

### Execute Suite
Run the full test suite from the project root:
```bash
mvn clean test
```
