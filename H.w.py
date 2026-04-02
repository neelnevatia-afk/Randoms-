import random
import string

def generate_random_string(length):
    # Combine lowercase and uppercase letters
    characters = string.ascii_lowercase + string.ascii_uppercase
    
    # Use random.choice to pick characters
    random_string = ''.join(random.choice(characters) for _ in range(length))
    
    return random_string

# Example usage
print("Random String:", generate_random_string(10))