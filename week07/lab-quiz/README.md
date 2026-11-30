# Week 7 Lab: Inventory Desk

## Testing
I ran the program with a makeup inventory (`M101` Lipstick, `M102` Mascara, `M103` Blush) and tested selling 10 units of `M102` when only 6 were in stock. The program blocked the sale and printed a warning message instead of letting stock drop below zero. I also tested the `stock`, `restock`, and `report` commands to make sure quantities and total inventory value updated properly.

## Changes After Testing
During testing, entering lowercase product codes like `m101` or typing extra spaces around commands caused invalid input errors. I added `.strip().upper()` for product codes and `.strip().lower()` for commands so the inputs are handled smoothly.
