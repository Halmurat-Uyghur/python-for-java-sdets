import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.testng.Assert;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Test;

/**
 * The UI "before" — a Selenium suite in a SEPARATE Maven module (pom-ui) from the API
 * tests above. Different project, different driver lifecycle, different CI job. Also
 * assumes the app is already up at a hardcoded host. The Python capstone puts this and
 * the API tests in one repo, sharing one live-server fixture.
 */
public class SeleniumStoreTest {
    private WebDriver driver;

    @BeforeMethod
    public void setUp() {
        driver = new ChromeDriver();
    }

    @AfterMethod
    public void tearDown() {
        driver.quit();
    }

    @Test
    public void addAndCheckout() {
        driver.get("http://localhost:8080/");
        driver.findElement(By.cssSelector("[data-testid='add-BOOK']")).click();
        driver.findElement(By.cssSelector("[data-testid='checkout']")).click();
        String total = driver.findElement(By.cssSelector("[data-testid='total']")).getText();
        Assert.assertEquals(total, "$39.99");
    }
}
