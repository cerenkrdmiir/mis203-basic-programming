## Week 08

### AI Tool Used
Gemini

### Prompt Used
Built the Campus Cafe Order Desk program across `cafe.py`, `storage.py`, and `main.py` using `MenuItem` and `Order` classes, text file persistence (`menu.txt`, `orders.txt`, `report.txt`), input validation, order history, and sales reporting.

### What did you change?
I structured the code into three separate modules with `Path(__file__)`-based data paths, added input checks for invalid quantities, unknown codes, and malformed menu lines, and formatted receipts, history, and report outputs to match the expected flow[cite: 4, 5, 6, 8, 9].

### Tests
- **Discount boundary (300 TRY vs. 299 TRY):** Ordered items totaling `300.00 TRY` subtotal and received a `30.00 TRY` (10%) discount (`270.00 TRY` total); tested `299.00 TRY` subtotal and confirmed `0.00 TRY` discount[cite: 3, 10].
- **Invalid line in `menu.txt`:** Added `Z99|Juice|drink|10|5` to `data/menu.txt` and confirmed the loader skipped the line and printed `Skipped line ...` without crashing[cite: 4, 10].
- **Missing `menu.txt` & persistence across runs:** Temporarily renamed `data/menu.txt` and verified the program printed `data/menu.txt not found. Create it first.` and exited cleanly; after restoring it and running twice, `history`, `report`, and updated stock persisted across runs[cite: 5, 6, 10].

### Why three files?
`cafe.py` handles domain models (`MenuItem` and `Order`) and pricing/stock rules, `storage.py` manages reading and writing text files safely, and `main.py` runs the interactive command loop. Splitting them into three files keeps each responsibility clear, makes debugging easier, and avoids putting all logic inside one large script[cite: 1, 2, 3, 4, 5, 10].
