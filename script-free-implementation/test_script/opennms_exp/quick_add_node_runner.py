from test_script.opennms_exp.test_script_2508201637_quick_add_node_FASTTEXT_300_SMALL_5_5_3 import testQuickAddNode
from test_script.opennms_exp.driver_manager import DriverManager


# Create a driver instance
driver_manager = DriverManager()

try:
    testQuickAddNode(driver_manager.get_driver())
    print("Test case 'testQuickAddNode' executed successfully. ✅")
except Exception as e:
    print(f"testQuickAddNode: Test case execution failed. ❌")
finally:
    # Clean up the driver
    driver_manager.quit()
