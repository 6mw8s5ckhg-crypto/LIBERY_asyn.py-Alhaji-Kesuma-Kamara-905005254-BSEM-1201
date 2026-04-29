LIBERY_asyn.py-Alhaji-Kesuma-Kamara-905005254-BSEM-1201
A simple Asyn library system created in python
Digital Library Async Simulation

This project is a simple asynchronous digital library system implemented using Python. It simulates how multiple users can borrow and return books at the same time using asynchronous programming concepts.
The project demonstrates concurrency, shared resource management, and safe access to data using `asyncio`.

 Project Overview

The system maintains a small in-memory library database where books can be either available or borrowed. Users interact with the system by attempting to borrow or return a book. Since multiple users may perform actions at the same time, asynchronous functions and a lock are used to ensure correct behavior.
Artificial delays are added to simulate real-world processing time, such as database access or request handling.

 Features

- Asynchronous programming using `async` and `await`
- Simulation of multiple users accessing the system concurrently
- Borrow and return book functionality
- Prevention of race conditions using `asyncio.Lock`
- Simulated processing delays to demonstrate non-blocking execution

How the System Works

- A shared dictionary stores book availability (`True` = available, `False` = borrowed)
- Multiple users attempt to borrow or return the same book concurrently
- A lock ensures that only one operation modifies the book data at a time
- Delays (`asyncio.sleep`) simulate real-life processing time and highlight concurrency



 
