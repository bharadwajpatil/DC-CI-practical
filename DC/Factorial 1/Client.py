import xmlrpc.client

# Connect to server
with xmlrpc.client.ServerProxy("http://localhost:8000/RPC2") as proxy:

    try:
        num = int(input("Enter number: "))

        result = proxy.calculate_factorial(num)

        print(f"Factorial of {num} is: {result}")

    except Exception as e:
        print("Error:", e)