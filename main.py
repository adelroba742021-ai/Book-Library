books=[]
name_book1=input('Enter the of a book you own : '.lower())
books.append(name_book1)

name_book2=input('Enter the of a book you own (or press  Enter to skip): '.lower() )

if name_book2:
 books.append(name_book2)
 print(f'\n Your library: {books}')
else:
 print(f'\n Your library is {books}')

future=[] 
book_future1=input('\nEnter the nameof a book you wish to have in the future:'.lower())
future.append(book_future1)

book_future2=input('Enter the name of anther book you wish to have (or press Enter to skip): '.lower() )

if book_future2:
  future.append(book_future2)
  print(f'\n Your wishlist: {future}')
  
else:
  print(f'\n Your wishlist {future}')


book_acquired=input('\nEnter the name of from your wishlist that you have acquired (or press Enter to skip): '.lower())
if book_acquired in future:
  books.append(book_acquired)
  future.remove(book_acquired)
  print(f'\nUpdated library: {books}')
  print(f'Updated wishlist: {future}')

else:
  print(f'\nUpdated library: {books}')
  print(f'Updated wishlist: {future}')

final_book=input('\nEnter the name of a book  from your library you wish to donate(or press Enter to skip): '.lower())
if final_book in books:
  books.remove(final_book)
  print(f'\nFinal library after Donations: {books}')\










