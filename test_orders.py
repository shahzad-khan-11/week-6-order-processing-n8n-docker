import json
import urllib.request
import urllib.error
import sys
import time

def send_order(order, use_test_webhook=False):
    webhook_type = "webhook-test" if use_test_webhook else "webhook"
    url = f"http://localhost:5678/{webhook_type}/1/webhook/orders"
    headers = {'Content-Type': 'application/json'}
    data = json.dumps(order).encode('utf-8')
    
    req = urllib.request.Request(url, data=data, headers=headers, method='POST')
    
    print(f"Sending Order {order['order_id']} ({order['customer']['city']}) to {url}...")
    try:
        with urllib.request.urlopen(req) as response:
            response_code = response.getcode()
            response_body = response.read().decode('utf-8')
            print(f"[OK] Success (HTTP {response_code})")
            try:
                parsed = json.loads(response_body)
                print(f"Response from n8n: {json.dumps(parsed, indent=2)}")
            except:
                print(f"Response from n8n: {response_body}")
    except urllib.error.HTTPError as e:
        print(f"[FAIL] Failed (HTTP {e.code}): {e.read().decode('utf-8')}")
    except urllib.error.URLError as e:
        print(f"[FAIL] Connection Error: {e.reason}")
        print("Please ensure n8n is running on port 5678 and the workflow is active/listening.")
    print("-" * 50)

def main():
    use_test_webhook = "--test" in sys.argv
    
    try:
        with open('orders.json', 'r', encoding='utf-8') as f:
            orders = json.load(f)
    except FileNotFoundError:
        print("Error: orders.json not found in the current directory.")
        sys.exit(1)
        
    print(f"Starting test run with {len(orders)} sample orders...")
    print(f"Targeting n8n {'TEST' if use_test_webhook else 'PRODUCTION'} webhook.\n")
    
    for order in orders:
        send_order(order, use_test_webhook)
        time.sleep(1) # delay between orders

if __name__ == '__main__':
    main()
