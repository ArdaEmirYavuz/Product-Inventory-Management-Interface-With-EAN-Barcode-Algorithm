# 📦 Product Inventory & EAN Barcode Management System

A lightweight, command-line interface (CLI) inventory management application written in Python. This project allows users to register new products with automatically generated EAN-8 style barcodes (complete with check-digit calculation), query stock levels, update product pricing or inventory counts, and remove items from the system.

## ✨ Features

- **Automated EAN Barcode Generation:** Generates unique 8-digit barcodes starting from a root number (`1234567`) using an EAN check-digit weighting algorithm (3x and 1x alternating weights modulo 10).
- **Product Registration:** Add new products with name, price, and stock quantity, stored in an in-memory nested dictionary structure.
- **Product Querying:** Look up product names and current stock quantities via their unique barcode numbers.
- **Product Updating:** Modify existing product prices or stock quantities safely with input validation.
- **Product Deletion:** Remove obsolete or discontinued products from the inventory by barcode.
- **Input Validation:** Built-in validators ensure numeric integrity for barcodes, prices, and stock quantities.

## 📁 Project Structure

```text
├── main.py                  # Entry point and interactive CLI menu loop
├── barcode.py               # EAN barcode generation and check-digit algorithm
├── newProductRegister.py    # Handles new product creation, validation, and storage
├── productQuery.py          # Handles barcode validation and product lookups
├── productUpdate.py         # Handles updating product prices and stock counts
└── productDelete.py         # Handles removing products from the inventory
