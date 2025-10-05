# Simple Order Management System Project

This project is a basic **Order Management System** for PyCon Davao 2025. It
handles creating orders (aggregate) with line items (e.g., products),
calculating totals, and persisting/retrieving them.

## Core Flow

Create an order for a customer, add items (product, qty, price),
compute total, save/load via persistence.

Currently, the user interacts with the software via the CLI and it currently
only has the ability to persist data to an orders.json file.

## New Requirements

- Add the ability to interact with the software via http (use Flask) through
  {POST,GET} /orders

- The user should be able to specify the type of entrypoint to use using the
  env var ENTRYPOINT

- Add the ability to persist data to the database at
  mysql+mysqlconnector://root:@localhost:3306/pycon_davao_2025

- The user should be able to specify the repository to use via the env var REPO

## Sample Data

```json
{
  "2f626b23-42cc-4577-b553-74f7fddd3772": {
    "customer_name": "Foo",
    "items": [
      {
        "product_name": "Banana",
        "quantity": 2,
        "unit_price": 1.5
      }
    ],
    "id": "2f626b23-42cc-4577-b553-74f7fddd3772"
  },
  "9f7ce919-82a8-438e-870c-91f77935f40e": {
    "customer_name": "Bar",
    "items": [
      {
        "product_name": "Durian",
        "quantity": 1,
        "unit_price": 7.25
      }
    ],
    "id": "9f7ce919-82a8-438e-870c-91f77935f40e"
  }
}
```
