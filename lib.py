import asyncio
from typing import Dict


books: Dict[str, bool] = {
    "math_book": True  
}

book_lock = asyncio.Lock()


async def borrow_book(user: str, book: str) -> None:
    print(f"{user} is trying to borrow {book}...")
    await asyncio.sleep(3) 
    async with book_lock:
        if books.get(book, False):
            books[book] = False
            print(f"{user} successfully borrowed {book}")
        else:
            print(f"{book} is not available for {user}")


async def return_book(user: str, book: str) -> None:
    print(f"{user} is returning {book}...")
    await asyncio.sleep(5) 

    async with book_lock:
        books[book] = True
        print(f"{user} successfully returned {book}")


async def main() -> None:
    await asyncio.gather(
        borrow_book("kesuma", "math_book"),
        borrow_book("joel", "math_book"),
        return_book("kesuma", "math_book"),
        borrow_book("Amisha", "math_book"),
    )


if __name__ == "__main__":
    asyncio.run(main())