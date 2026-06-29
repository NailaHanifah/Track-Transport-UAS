import concurrent.futures
import requests
import time

# Alamat target simulasi kamu
URL = "http://localhost:8000"
# Jumlah simulasi operator/pengguna simultan (Sesuai Soal 2c)
TOTAL_OPERATORS = 100 

def send_request(user_id):
    start_time = time.time()
    try:
        response = requests.get(URL, timeout=5)
        latency = (time.time() - start_time) * 1000  # Ubah ke milidetik (ms)
        return response.status_code, latency
    except Exception:
        return "Error", 0

if __name__ == "__main__":
    print(class_banner := "="*50)
    print(f"STARTING LOAD TESTING: {TOTAL_OPERATORS} SIMULTANEOUS OPERATORS")
    print(class_banner)
    
    start_test = time.time()
    latencies = []
    success_count = 0
    error_count = 0

    # Menjalankan 100 request secara bersamaan (Multi-threading)
    with concurrent.futures.ThreadPoolExecutor(max_workers=TOTAL_OPERATORS) as executor:
        results = list(executor.map(send_request, range(TOTAL_OPERATORS)))

    for status, latency in results:
        if status == 200:
            success_count += 1
            latencies.append(latency)
        else:
            error_count += 1

    total_time = time.time() - start_test
    avg_latency = sum(latencies) / len(latencies) if latencies else 0
    throughput = TOTAL_OPERATORS / total_time

    # Menampilkan tabel matriks hasil pengujian non-fungsional
    print("\n" + "="*20 + " SUMMARY REPORT " + "="*20)
    print(f"Total Requests (Samples) : {TOTAL_OPERATORS}")
    print(f"Successful Requests      : {success_count}")
    print(f"Failed Requests (Errors) : {error_count}")
    print(f"Error Rate (%)           : {(error_count/TOTAL_OPERATORS)*100:.2f}%")
    print(f"Average Response Time    : {avg_latency:.2f} ms")
    print(f"Min Response Time        : {min(latencies):.2f} ms" if latencies else "Min Response Time: 0 ms")
    print(f"Max Response Time        : {max(latencies):.2f} ms" if latencies else "Max Response Time: 0 ms")
    print(f"Throughput               : {throughput:.2f} requests/sec")
    print("="*56)