import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;

/**
 * The classic TestNG parallel-safety trick: one WebDriver per THREAD, because
 * parallel methods share the JVM heap. pytest-xdist runs separate PROCESSES, so
 * this whole pattern is unnecessary there — see Module 4, lesson 03.
 */
public final class DriverFactory {
    private static final ThreadLocal<WebDriver> DRIVER =
        ThreadLocal.withInitial(ChromeDriver::new);

    public static WebDriver get() {
        return DRIVER.get();
    }

    public static void quit() {
        DRIVER.get().quit();
        DRIVER.remove();
    }
}
