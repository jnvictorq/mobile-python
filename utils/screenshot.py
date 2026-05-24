import os
from datetime import datetime

def take_screenshot(driver, name):

    base = os.path.join("evidence", "screenshots")
    os.makedirs(base, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(base, f"{name}_{timestamp}.png")

    driver.save_screenshot(file_path)

    print("Screenshot guardado en:", file_path)

    return file_path