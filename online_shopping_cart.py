"""
Exercise 1: Shopping Cart System
Scenario: Build a simple shopping cart for an online store

Use a list to store item names: ['apple', 'bread', 'milk']
Use a dictionary to track quantities: {'apple': 3, 'bread': 1, 'milk': 2}
Tasks: Add items, remove items, update quantities, calculate total items
"""

cart_items = ['bread', 'vegetables', 'eggs', 'milk', 'chocolates']
items_quantity = {'bread' : 1, 'vegetables': 10, 'eggs' : 6, 'milk':1, 'chocolate' : 4}

print('\n ======initial Shopping cart======')
print(cart_items)
print(items_quantity)

print('\n ======Add Item in the cart======')
new_item = 'banana'
new_quantity = 4

#Add item in the cart_items
if new_item not in cart_items:
    cart_items.append(new_item)
    print(f'The {new_item} added in the list {cart_items}')
else:
    print(f'The {new_item} is already in {cart_items}')
    
#update the quantity of new item
items_quantity[ new_item] = new_quantity
print(f'set quantity of {new_item} to {new_quantity}')

#remove items in the cart_items
print('\n ======remove Item from the cart======')

remove_item = 'vegetables'

if remove_item in cart_items:
    cart_items.remove(remove_item)
    del items_quantity[remove_item]
    print(f'{remove_item} and its quantity is removed from the {cart_items}')
else:
    print(f'The {remove_item} is not in the list')

# 3. UPDATE QUANTITIES
print("\n=== Updating Quantities ===")
items_quantity['bread'] = 5  # Update existing item
items_quantity['eggs'] = 12  # Update existing item

print('\n ======final Shopping cart======')
print(cart_items)
print(items_quantity)
