from test_script.opennms_exp.test_script_2508200759_events_page_FASTTEXT_300_SMALL_5_5_3 import testNodeIdNotFoundPage
from test_script.opennms_exp.driver_manager import DriverManager


# Create a driver instance
driver_manager = DriverManager()

try:
    testNodeIdNotFoundPage(driver_manager.get_driver())
    print("Test case 'testNodeIdNotFoundPage' executed successfully. ✅")
except Exception as e:
    print(f"testNodeIdNotFoundPage: Test case execution failed. ❌")
finally:
    # Clean up the driver
    driver_manager.quit()
