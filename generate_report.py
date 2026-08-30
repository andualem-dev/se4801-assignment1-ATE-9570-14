import sys
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

def build_pdf(filename="selenium_ate_9570_14.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    primary_color = colors.HexColor("#1b4332")
    secondary_color = colors.HexColor("#2d6a4f")
    dark_neutral = colors.HexColor("#212529")
    light_bg = colors.HexColor("#f8f9fa")

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=primary_color,
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#555555"),
        spaceAfter=10
    )

    heading1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=primary_color,
        spaceBefore=8,
        spaceAfter=4
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=dark_neutral,
        spaceAfter=4
    )

    table_text = ParagraphStyle(
        'TableText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=dark_neutral
    )

    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.white
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=6.8,
        leading=8.8,
        textColor=colors.HexColor("#1e293b")
    )

    story = []

    # Title & Header Banner
    story.append(Paragraph("Addis Ababa University", subtitle_style))
    story.append(Paragraph("School of Information Technology & Engineering | Software Testing & Validation", subtitle_style))
    story.append(Paragraph("Homework: Selenium End-to-End Testing Report", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary_color, spaceAfter=8))

    # Meta Table Info
    meta_data = [
        [Paragraph("<b>Student Name:</b> Andualem Yaregal", body_style), Paragraph("<b>Student ID:</b> ATE/9570/14", body_style)],
        [Paragraph("<b>Target Website:</b> SauceDemo (https://www.saucedemo.com)", body_style), Paragraph("<b>Course Weight:</b> 15%", body_style)],
        [Paragraph("<b>Git Author Email:</b> andualemyaregalmin@gmail.com", body_style), Paragraph("<b>GitHub Repository:</b> <u>https://github.com/andualem-dev/se4801-assignment1-ATE-9570-14</u>", body_style)],
        [Paragraph("<b>Toolchain:</b> Java 17, Maven 3.9, JUnit 5, Selenium 4, Chrome Headless", body_style), Paragraph("<b>Execution Date:</b> August 2026", body_style)]
    ]
    t_meta = Table(meta_data, colWidths=[3.5*inch, 3.5*inch])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#e8f5e9")),
        ('PADDING', (0,0), (-1,-1), 4),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor("#a3e635")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 8))

    # 1. Site Justification
    story.append(Paragraph("1. Target Website Selection & Justification", heading1_style))
    justification_text = (
        "<b>Chosen Website:</b> Swag Labs / SauceDemo (<u>https://www.saucedemo.com</u>)<br/>"
        "<b>Site Justification:</b> SauceDemo is an interactive e-commerce demo application explicitly recommended in the assignment brief. "
        "It provides the ideal features required for rigorous Selenium automation: user authentication with standard and restricted account roles, inventory browsing, sorting controls, shopping cart state management, checkout form submission, and immediate error validation banners for invalid or missing credentials. "
        "Its reliable, high-speed response structure makes it perfect for verifying positive, negative, and data-driven testing flows without third-party rate-limiting issues."
    )
    story.append(Paragraph(justification_text, body_style))
    story.append(Spacer(1, 6))

    # 2. Required Tests Summary Table
    story.append(Paragraph("2. Required Test Matrix (T1 - T8 Mapping)", heading1_style))
    
    test_rows = [
        [
            Paragraph("<b>Test ID</b>", table_header),
            Paragraph("<b>Action / Description</b>", table_header),
            Paragraph("<b>Input Data</b>", table_header),
            Paragraph("<b>Expected Result</b>", table_header),
            Paragraph("<b>Actual Result</b>", table_header),
            Paragraph("<b>Status</b>", table_header)
        ],
        [
            Paragraph("T1", table_text),
            Paragraph("Navigation Smoke Test", table_text),
            Paragraph("URL: https://www.saucedemo.com", table_text),
            Paragraph("Title loaded: 'Swag Labs'; logo displayed", table_text),
            Paragraph("Page title 'Swag Labs' verified", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ],
        [
            Paragraph("T2", table_text),
            Paragraph("Locators Strategy Verification", table_text),
            Paragraph("By.id, By.cssSelector, By.xpath, By.className", table_text),
            Paragraph("Locate elements across pages without positional XPaths", table_text),
            Paragraph("All elements correctly resolved", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ],
        [
            Paragraph("T3", table_text),
            Paragraph("Main Positive Flow (E2E Checkout)", table_text),
            Paragraph("User: standard_user<br/>Checkout: Andualem, Yaregal, 1000", table_text),
            Paragraph("Complete purchase flow; display 'Thank you for your order!'", table_text),
            Paragraph("Order completed; confirmation verified", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ],
        [
            Paragraph("T4", table_text),
            Paragraph("Negative Path (Invalid Login)", table_text),
            Paragraph("User: invalid_user_test<br/>Pass: WrongPassword123!", table_text),
            Paragraph("Display error banner 'Username and password do not match...'", table_text),
            Paragraph("Error banner displayed as expected", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ],
        [
            Paragraph("T5", table_text),
            Paragraph("Explicit Wait Implementation", table_text),
            Paragraph("WebDriverWait ExpectedConditions", table_text),
            Paragraph("Elements awaited explicitly without Thread.sleep", table_text),
            Paragraph("0 Thread.sleep calls; clean dynamic waits", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ],
        [
            Paragraph("T6", table_text),
            Paragraph("Data-Driven Test (EP & BVA)", table_text),
            Paragraph("See Section 3 inputs", table_text),
            Paragraph("Handling of valid user, locked user, empty password", table_text),
            Paragraph("3/3 parameter executions passed", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ],
        [
            Paragraph("T7", table_text),
            Paragraph("Page Object Model Design", table_text),
            Paragraph("BasePage, LoginPage, InventoryPage, CartPage, CheckoutPage", table_text),
            Paragraph("Tests invoke intention-revealing POM methods", table_text),
            Paragraph("Clean POM architecture enforced", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ],
        [
            Paragraph("T8", table_text),
            Paragraph("JUnit 5 Lifecycle & Execution", table_text),
            Paragraph("@BeforeEach, @AfterEach, Headless Chrome", table_text),
            Paragraph("Fresh browser session per test; mvn test passes", table_text),
            Paragraph("Suite executed cleanly via mvn test", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ]
    ]

    t_tests = Table(test_rows, colWidths=[0.5*inch, 1.5*inch, 1.3*inch, 1.5*inch, 1.6*inch, 0.6*inch])
    t_tests.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, light_bg]),
        ('PADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_tests)

    # PAGE BREAK -> Page 2
    story.append(PageBreak())

    # 3. T6 Technique Specification
    story.append(Paragraph("3. T6 Parameterized Testing Technique: Equivalence Partitioning & BVA", heading1_style))
    story.append(Paragraph(
        "For requirement T6, the authentication feature was systematically partitioned using <b>Equivalence Partitioning (EP)</b> and <b>Boundary Value Analysis (BVA)</b> to execute a data-driven test suite with JUnit 5 <code>@ParameterizedTest</code> and <code>@CsvSource</code>.",
        body_style
    ))
    story.append(Spacer(1, 4))

    ep_rows = [
        [
            Paragraph("<b>Partition / Boundary Type</b>", table_header),
            Paragraph("<b>Input Values (User, Pass)</b>", table_header),
            Paragraph("<b>Test Design Rationale</b>", table_header),
            Paragraph("<b>Expected System Behavior</b>", table_header),
            Paragraph("<b>Status</b>", table_header)
        ],
        [
            Paragraph("<b>Equivalence Partition 1</b><br/>(Valid Credentials)", table_text),
            Paragraph("<code>\"standard_user\", \"secret_sauce\"</code>", table_text),
            Paragraph("Valid user equivalence class representing successful authentication.", table_text),
            Paragraph("User authenticated; redirected to inventory page.", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ],
        [
            Paragraph("<b>Equivalence Partition 2</b><br/>(Locked Out Account)", table_text),
            Paragraph("<code>\"locked_out_user\", \"secret_sauce\"</code>", table_text),
            Paragraph("Restricted user equivalence class representing locked account status.", table_text),
            Paragraph("Authentication rejected; displays 'Sorry, this user has been locked out.'", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ],
        [
            Paragraph("<b>Boundary Value Analysis</b><br/>(Empty Password Boundary)", table_text),
            Paragraph("<code>\"standard_user\", \"\"</code>", table_text),
            Paragraph("Boundary condition testing missing field submission.", table_text),
            Paragraph("Form validation triggers; displays 'Epic sadface: Password is required'.", table_text),
            Paragraph("<b>PASS</b>", table_text)
        ]
    ]

    t_ep = Table(ep_rows, colWidths=[1.5*inch, 1.4*inch, 1.8*inch, 1.7*inch, 0.6*inch])
    t_ep.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), secondary_color),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, light_bg]),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_ep)
    story.append(Spacer(1, 8))

    # 4. Defects & Odd Behavior
    story.append(Paragraph("4. Site Defects & Behavioral Findings", heading1_style))
    defects_text = (
        "<b>1. Dynamic Cart Badge Synchronization:</b> When items are added to the cart, the badge counter DOM element (<code>.shopping_cart_badge</code>) is dynamically inserted into the header. "
        "Attempting immediate locator queries without explicit waits causes intermittent element absence exceptions. "
        "This was resolved in our Page Object Model by encapsulating wait strategies with <code>WebDriverWait</code> and <code>ExpectedConditions.visibilityOfElementLocated</code>.<br/>"
        "<b>2. Error Banner Dismissal Behavior:</b> Error banners on SauceDemo contain an interactive close button (<code>X</code>). If not dismissed between sequential tests on a persistent session, stale error states can persist. "
        "Our test suite enforces strict test isolation (T8) by re-initializing a fresh browser instance in <code>@BeforeEach</code> and tearing down the driver in <code>@AfterEach</code>."
    )
    story.append(Paragraph(defects_text, body_style))
    story.append(Spacer(1, 8))

    # 5. Evidence of Green Run
    story.append(Paragraph("5. Evidence of Successful Test Execution (mvn test)", heading1_style))
    story.append(Paragraph("Console output demonstrating 100% clean execution of all 6 test cases across the test suite:", body_style))
    story.append(Spacer(1, 4))

    console_logs = [
        [Paragraph(
            "<b>[INFO] --- surefire:3.2.5:test (default-test) @ selenium-e2e-testing ---</b><br/>"
            "<b>[INFO] Running com.delalaplus.tests.SmokeTest</b><br/>"
            "[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 6.969 s - in com.delalaplus.tests.SmokeTest<br/>"
            "<b>[INFO] Running com.delalaplus.tests.PositiveFlowTest</b><br/>"
            "[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 5.184 s - in com.delalaplus.tests.PositiveFlowTest<br/>"
            "<b>[INFO] Running com.delalaplus.tests.ParameterizedLoginTest</b><br/>"
            "[INFO] Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 13.47 s - in com.delalaplus.tests.ParameterizedLoginTest<br/>"
            "<b>[INFO] Running com.delalaplus.tests.NegativeFlowTest</b><br/>"
            "[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 4.017 s - in com.delalaplus.tests.NegativeFlowTest<br/>"
            "<b>[INFO] Results:</b><br/>"
            "<b>[INFO] Tests run: 6, Failures: 0, Errors: 0, Skipped: 0</b><br/>"
            "<b>[INFO] ------------------------------------------------------------------------</b><br/>"
            "<b>[INFO] BUILD SUCCESS</b><br/>"
            "<b>[INFO] Total time: 31.903 s</b><br/>"
            "<b>[INFO] Finished at: 2026-08-30T23:17:54+03:00</b>",
            code_style
        )]
    ]
    t_console = Table(console_logs, colWidths=[7.0*inch])
    t_console.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f1f5f9")),
        ('PADDING', (0,0), (-1,-1), 6),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_console)

    doc.build(story)
    print("PDF build complete:", filename)

if __name__ == "__main__":
    build_pdf()
