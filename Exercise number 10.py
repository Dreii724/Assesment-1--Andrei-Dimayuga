#Exercise 10

# Function to check if a number is even or odd
def check_even_or_odd(number):
    if number % 2 == 0:
        return f"The number {number} is even."
    else:
        return f"The number {number} is odd."

# Main function
def main():
    # Ask the user for a number
    num = int(input("Enter a number: "))
    
    # Call the function and get the result
    result = check_even_or_odd(num)
    
    # Print the result
    print(result)

# Call the main function
main()

