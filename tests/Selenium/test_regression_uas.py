from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    # Buka alamat server python lokal
    driver.get("http://127.0.0.1:8000")
    driver.maximize_window()
    time.sleep(2)
    
    # 1. Jalankan TC-01: Masukkan VIN dan klik Process Scan
    vin_input = driver.find_element(By.ID, "vin_input")
    vin_input.send_keys("1HGCM82633A123456") # Teks referensi beralamat sudah dihapus di sini
    time.sleep(1)
    
    scan_button = driver.find_element(By.ID, "scan_btn")
    scan_button.click()
    time.sleep(2) # Menunggu form simulator muncul
    
    # 2. Jalankan TC-09: Geser slider ABS hingga memicu status anomali
    abs_slider = driver.find_element(By.ID, "abs_sensor_slider")
    # Menggeser paksa nilai slider ke 6.0V (anomali) menggunakan JavaScript eksekutor
    driver.execute_script("arguments[0].value = 6.0; arguments[0].dispatchEvent(new Event('input'))", abs_slider)
    time.sleep(3)
    
    # 3. Ambil Screenshot sebagai bukti sah pengetesan individu
    driver.save_screenshot("bukti_selenium_uas.png")
    print("Pengujian Regresi dengan Selenium Sukses Menangkap Bukti!")

finally:
    driver.quit()