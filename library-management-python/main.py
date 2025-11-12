from src.library import Library
from src.book import Book
from src.borrower import Borrower
from datetime import datetime

def pretty_book(b: Book):
    return f"{b.title} by {b.author} | ISBN: {b.isbn} | Genre: {b.genre} | Qty: {b.quantity}"

def main_menu():
    lib = Library()

    # Add some demo data
    lib.add_book(Book(title="The Hobbit", author="J.R.R. Tolkien", isbn="9780547928227", genre="Fantasy", quantity=3))
    lib.add_book(Book(title="Clean Code", author="Robert C. Martin", isbn="9780132350884", genre="Programming", quantity=2))
    lib.add_borrower(Borrower(name="Pooja Reddy", contact="poojareddy7386@gmail.com", membership_id="M1001"))

    while True:
        print('\n--- Library Menu ---')
        print('1. Add Book\n2. Update Book\n3. Remove Book\n4. List Books')
        print('5. Add Borrower\n6. Update Borrower\n7. Remove Borrower\n8. List Borrowers')
        print('9. Borrow Book\n10. Return Book\n11. Search Books\n12. Check Overdue\n0. Exit')
        choice = input('Enter choice: ').strip()

        try:
            if choice == '0':
                break
            elif choice == '1':
                title = input('Title: ').strip()
                author = input('Author: ').strip()
                isbn = input('ISBN: ').strip()
                genre = input('Genre: ').strip()
                qty = int(input('Quantity: ').strip())
                lib.add_book(Book(title=title, author=author, isbn=isbn, genre=genre, quantity=qty))
                print('Book added.')
            elif choice == '2':
                isbn = input('ISBN to update: ').strip()
                title = input('New title (leave blank to skip): ').strip() or None
                author = input('New author (leave blank to skip): ').strip() or None
                genre = input('New genre (leave blank to skip): ').strip() or None
                qty_in = input('New quantity (leave blank to skip): ').strip()
                qty = int(qty_in) if qty_in else None
                if lib.update_book(isbn, title=title, author=author, genre=genre, quantity=qty):
                    print('Book updated.')
                else:
                    print('Book not found.')
            elif choice == '3':
                isbn = input('ISBN to remove: ').strip()
                if lib.remove_book(isbn):
                    print('Book removed.')
                else:
                    print('Book not found.')
            elif choice == '4':
                for b in lib.list_books():
                    print(pretty_book(b))
            elif choice == '5':
                name = input('Name: ').strip()
                contact = input('Contact: ').strip()
                mid = input('Membership ID: ').strip()
                lib.add_borrower(Borrower(name=name, contact=contact, membership_id=mid))
                print('Borrower added.')
            elif choice == '6':
                mid = input('Membership ID to update: ').strip()
                name = input('New name (leave blank to skip): ').strip() or None
                contact = input('New contact (leave blank to skip): ').strip() or None
                if lib.update_borrower(mid, name=name, contact=contact):
                    print('Borrower updated.')
                else:
                    print('Borrower not found.')
            elif choice == '7':
                mid = input('Membership ID to remove: ').strip()
                if lib.remove_borrower(mid):
                    print('Borrower removed.')
                else:
                    print('Borrower not found.')
            elif choice == '8':
                for br in lib.list_borrowers():
                    print(f"{br.name} | {br.contact} | ID: {br.membership_id} | Borrowed: {len(br.borrowed)}") 
            elif choice == '9':
                mid = input('Membership ID: ').strip()
                isbn = input('ISBN to borrow: ').strip()
                ok = lib.borrow_book(mid, isbn)
                if ok:
                    print('Borrowed successfully. Due in 14 days.')
                else:
                    print('Book not available currently.')
            elif choice == '10':
                mid = input('Membership ID: ').strip()
                isbn = input('ISBN to return: ').strip()
                ok = lib.return_book(mid, isbn)
                if ok:
                    print('Returned successfully.')
                else:
                    print('Return failed (not borrowed or wrong ID).')
            elif choice == '11':
                q = input('Search by (title/author/genre): ').strip().lower()
                term = input('Search term: ').strip()
                if q == 'title':
                    res = lib.search_by_title(term)
                elif q == 'author':
                    res = lib.search_by_author(term)
                else:
                    res = lib.search_by_genre(term)
                if res:
                    for b in res:
                        print(pretty_book(b))
                else:
                    print('No results.')
            elif choice == '12':
                mid = input('Membership ID to check overdue: ').strip()
                overdue = lib.check_overdue_for_borrower(mid)
                if overdue:
                    for rec in overdue:
                        print(f"ISBN: {rec.isbn} | Due: {rec.due_date}")
                else:
                    print('No overdue books or borrower not found.')
            else:
                print('Invalid choice.')
        except Exception as e:
            print('Error:', e)

if __name__ == '__main__':
    main_menu()
