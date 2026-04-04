import requests
from datetime import datetime

# This class handles all file-related operations
class FileManager:
    def __init__(self, notes_file: str, log_file: str):
        # store file names for notes and logs
        self.notes_file = notes_file
        self.log_file = log_file

    def write_notes(self):
        # initial topics to write into file
        lines = [
            "Topic 1: Variables store data. Python is dynamically typed.\n",
            "Topic 2: Lists are ordered and mutable.\n",
            "Topic 3: Dictionaries store key-value pairs.\n",
            "Topic 4: Loops automate repetitive tasks.\n",
            "Topic 5: Exception handling prevents crashes.\n",
        ]

        # open file in write mode (overwrites existing content)
        with open(self.notes_file, "w", encoding="utf-8") as file:
            file.writelines(lines)

        print("File written successfully.")

    def append_notes(self):
        # extra topics to add later
        extra_lines = [
            "Topic 6: Functions help organize reusable logic.\n",
            "Topic 7: APIs allow programs to communicate with other services.\n",
        ]

        # open file in append mode (adds to existing content)
        with open(self.notes_file, "a", encoding="utf-8") as file:
            file.writelines(extra_lines)

        print("Lines appended.")

    def read_and_print_notes(self):
        # read file content
        with open(self.notes_file, "r", encoding="utf-8") as file:
            lines = file.readlines()

        # print each line with numbering
        for index, line in enumerate(lines, start=1):
            print(f"{index}. {line.strip()}")

        print(f"Total number of lines: {len(lines)}")

        return lines

    def search_keyword_in_notes(self, keyword: str):
        # search for keyword in file
        with open(self.notes_file, "r", encoding="utf-8") as file:
            lines = file.readlines()

        found = False

        # check each line for keyword (case-insensitive)
        for line in lines:
            if keyword.lower() in line.lower():
                print(line.strip())
                found = True

        # if nothing found
        if not found:
            print(f'No lines found containing "{keyword}".')

    def log_error(self, function_name: str, error_type: str, message: str):
        # create timestamp for log
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # format log message
        log_entry = f"[{timestamp}] ERROR in {function_name}: {error_type} — {message}\n"

        # append log to file
        with open(self.log_file, "a", encoding="utf-8") as file:
            file.write(log_entry)

    def print_log_file(self):
        print("\nContents of error_log.txt:")

        # read and print full log file
        with open(self.log_file, "r", encoding="utf-8") as file:
            print(file.read())

    def clear_log_file(self):
        # reset log file for fresh run
        with open(self.log_file, "w", encoding="utf-8") as file:
            file.write("")


# This class handles API operations
class ProductAPI:
    def __init__(self, file_manager: FileManager):
        self.base_url = "https://dummyjson.com/products"
        self.file_manager = file_manager

    def fetch_products(self, limit=20):
        # create URL with limit
        url = f"{self.base_url}?limit={limit}"

        try:
            # send GET request
            response = requests.get(url, timeout=5)
            response.raise_for_status()  # raise error if request fails
            data = response.json()
            return data["products"]

        except requests.exceptions.ConnectionError as error:
            print("Connection failed. Please check your internet.")
            self.file_manager.log_error("fetch_products", "ConnectionError", str(error))

        except requests.exceptions.Timeout as error:
            print("Request timed out. Try again later.")
            self.file_manager.log_error("fetch_products", "Timeout", str(error))

        except Exception as error:
            print(f"Unexpected error: {error}")
            self.file_manager.log_error("fetch_products", type(error).__name__, str(error))

        return []

    def print_products_table(self, products):
        # print table header
        print("\nID  | Title                          | Category      | Price    | Rating")
        print("----|--------------------------------|---------------|----------|-------")

        # print each product in formatted table
        for product in products:
            print(
                f'{product["id"]:<3} | '
                f'{product["title"][:30]:<30} | '
                f'{product["category"][:13]:<13} | '
                f'${product["price"]:<8.2f} | '
                f'{product["rating"]:.2f}'
            )

    def filter_and_sort_products(self, products):
        filtered = []

        # filter products with rating >= 4.5
        for product in products:
            if product["rating"] >= 4.5:
                filtered.append(product)

        # sort by price (descending)
        filtered.sort(key=lambda product: product["price"], reverse=True)

        return filtered

    def fetch_laptops(self):
        url = f"{self.base_url}/category/laptops"

        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            data = response.json()
            return data["products"]

        except Exception as error:
            print(f"Error: {error}")
            self.file_manager.log_error("fetch_laptops", type(error).__name__, str(error))

        return []

    def add_product(self):
        url = f"{self.base_url}/add"

        # dummy product data
        payload = {
            "title": "My Custom Product",
            "price": 999,
            "category": "electronics",
            "description": "A product I created via API"
        }

        try:
            # send POST request
            response = requests.post(url, json=payload, timeout=5)
            response.raise_for_status()

            print("\nPOST Response:")
            print(response.json())

        except Exception as error:
            print(f"Error: {error}")
            self.file_manager.log_error("add_product", type(error).__name__, str(error))

    def lookup_product(self, product_id: int):
        url = f"{self.base_url}/{product_id}"

        try:
            response = requests.get(url, timeout=5)

            # check if product not found
            if response.status_code == 404:
                print("Product not found.")
                return

            # if found
            if response.status_code == 200:
                product = response.json()
                print(f'Title: {product["title"]}')
                print(f'Price: ${product["price"]:.2f}')
                return

        except Exception as error:
            print(f"Error: {error}")


# simple safe division function
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"


# safe file reading
def read_file_safe(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")


# TASK 1
def task_1_file_read_write(file_manager: FileManager):
    print("\nTASK 1 - FILE READ & WRITE BASICS")

    file_manager.write_notes()
    file_manager.append_notes()
    file_manager.read_and_print_notes()

    keyword = input("Enter a keyword: ")
    file_manager.search_keyword_in_notes(keyword)


# TASK 2
def task_2_api_integration(api: ProductAPI):
    print("\nTASK 2 - API INTEGRATION")

    products = api.fetch_products()
    api.print_products_table(products)


# TASK 3
def task_3_exception_handling(api: ProductAPI):
    print("\nTASK 3 - EXCEPTION HANDLING")

    print(safe_divide(10, 2))
    print(safe_divide(10, 0))

    read_file_safe("python_notes.txt")


# TASK 4
def task_4_logging(file_manager: FileManager, api: ProductAPI):
    print("\nTASK 4 - LOGGING")

    file_manager.print_log_file()


# main function to run everything
def main():
    file_manager = FileManager("python_notes.txt", "error_log.txt")
    api = ProductAPI(file_manager)

    file_manager.clear_log_file()

    task_1_file_read_write(file_manager)
    task_2_api_integration(api)
    task_3_exception_handling(api)
    task_4_logging(file_manager, api)


# run program
if __name__ == "__main__":
    main()
