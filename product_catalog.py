from product_data import products

# TODO: Step 1 - Print out the products to see the data that you are working with.
print("Available Products:")
for product in products:
    print(f"{product['name']}: {product['tags']}")



# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.
customer_preferences = []

response = ""
while response != "N":
    print("Input a preference:")
    preference = input()
    customer_preferences.append(preference)
    response = input("Do you want to add another preference? (Y/N): ").strip().upper()

# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.
unique_customer_preferences = set(customer_preferences)

# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []
for product in products:
    converted_product = {
        "name": product["name"],
        "tags": set(product["tags"]) 
    }
    converted_products.append(converted_product)

# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    '''
    Args:
        product_tags (set): A set of tags associated with a product.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        int: The number of matching tags between the product and customer.
    '''
    return len(product_tags & customer_tags)  


# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    '''
    Args:
        products (list): A list of product dictionaries.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        list: A list of products containing product names and their match counts.
    '''
    product_scores = []

    for product in products:
        match_count = count_matches(product["tags"], customer_tags)
        product_scores.append({
            "name": product["name"],
            "matches": match_count
        })

    sorted_products = sorted(product_scores, key=lambda x: x["matches"], reverse=True)
    return sorted_products


# TODO: Step 7 - Call your function and print the results
recommended = recommend_products(converted_products, unique_customer_preferences)

print("\nRecommended Products:")
for product in recommended:
    print(f"{product['name']} - {product['matches']} matching tag(s)")

# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
# 2. How might this code change if you had 1000+ products?
'''There are two core operations used throughout this program: loops and intersections
The first use of a loop I had was in step 1 where I had the program go through
each item in product_data to print out its name and tags as separate items.
This makes it easy for a customer to read the type of tags and it makes it easier for the program to read 
because it converts each item from a dictionary to its own separate item which is easier for the program to read.
A loop is also also used in steps 2, 4, 6, and 7 because in each step we are required to go over multiple iterations
of data and without the loop, we would just go over the first item in the set, list, etc.
The only intersection I used was in step 5 because in that step we were required to see which product tags were consistent
with the customer preferences entered. Functions were also a crucial part of the program because they allowed simple functions,
that if entered into the main code would complicate things, that could simply be called upon when needed.
There are three main changes I would make if there were more than 1000 products. First I would limit the amount of item printed 
in the first step so that the output isn't slowed and it doens't overwhelm the user, so I would limit the out put there to the first 10 or 20.
I would also limit the product recommendations to the end to only the first 20 or so. After that you geneally reach the point where
products don't match what you are looking for. Speaking of products that don't match, I would try to get rid of any products that have zero matches.
They serve no purpose for what the customer is looking for and only serve to clutter the output.'''