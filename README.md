# Selenium End-to-End Testing Suite

**Student Name:** Andualem Yaregal  
**Student ID:** ATE/9570/14  
**Course:** Software Testing and Validation  
**Target Website:** DelalaPlus (https://delalaplus.com/en)  

---

## Project Overview
This repository contains an automated end-to-end (E2E) testing suite built using **Java 17**, **Maven**, **JUnit 5**, and **Selenium 4** targeting the DelalaPlus marketplace website (`https://delalaplus.com/en`).

### Test Coverage (Requirements T1 - T8)
- **T1 Navigation Smoke Test:** `SmokeTest.java` verifies page loading and page title assertions (`Buy & Sell Anything`).
- **T2 Locator Strategies:** Demonstrates `By.className`, `By.cssSelector`, and non-positional `By.xpath` across Page Objects.
- **T3 Positive User Flow:** `PositiveFlowTest.java` executes the main search workflow and asserts results rendering.
- **T4 Negative Path:** `NegativeFlowTest.java` attempts invalid login and asserts authentication error/blocking response.
- **T5 Explicit Wait Strategy:** Uses `WebDriverWait` with `ExpectedConditions` in `BasePage.java` for dynamic SPA element handling. **Strictly 0 `Thread.sleep` calls.**
- **T6 Parameterized Data-Driven Test:** `ParameterizedSearchTest.java` tests 3 distinct input values derived from **Equivalence Partitioning (EP)** and **Boundary Value Analysis (BVA)** (`electronics`, `   `, `@#$%^&*`).
- **T7 Page Object Model (POM):** Clean modular encapsulation in `BasePage`, `HomePage`, `SearchPage`, and `LoginPage`.
- **T8 Test Lifecycle:** `@BeforeEach` initializes headless Chrome driver; `@AfterEach` quits browser. Entire suite executes via `mvn test`.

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
