# iterable objects are:
# list, tuple, dictionary, set, string

# by the help of iterable objects we can create iterators using iter() function

# ITERATORS:
# An iterator is just an object which contains countable number of values and 
# it can be iterated upon, meaning that you can traverse through all the values.

# iter() ---> when we want to convert an iterable object into an iterator object.
# next() ---> when we want to get the next value from an iterator object.

s = "MUNEEB"
it = iter(s)

print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))

# Iterable = something you can loop over (for it). It has an __iter__() method that gives you an iterator.

# Iterator = the thing that actually does the looping. It has __next__() which gives one value at a time, 
# and raises StopIteration when done.

# Think of it like a book (iterable) and a bookmark (iterator). 
# The book doesn't track your reading position — the bookmark does. You can have multiple bookmarks in the same book.