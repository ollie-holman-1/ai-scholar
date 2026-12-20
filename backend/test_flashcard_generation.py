from services.generation import create_flashcards

cards = create_flashcards('Everyday language is often ambiguous. For example, there are two ways to interpret the following headline from The Mail Online (July 2020): ”One person in the US dies from Covid-19 every minute” The natural way to interpret it is as follows: Every minute there is a US citizen who dies of Covid-19. The second possible interpretation, which is the strict logical one, is that there exists a single US citizen, person X, who dies from Covid-19 every minute, and also magically resurrects every minute. Of course we all interpret such headlines naturally in the right way, but in mathematics one needs to be precise when formulating statements, as there there should be no ambiguity. Logic provides us with a framework to reason and communicate in a precise manner in mathematics. Examples of true mathematical statements include: (1) There are infinitely many prime numbers. (2) √2 is an irrational number. (3) There are only 2 rectangles with integer side lengths of which the area is equal to the perimeter. (4) If 6 people meet in a party, then there are 3 people that each know each other, or, there are 3 people none of which knows the other. (5) If p(n) is the number of primes less than or equal to n, then lim n→∞ p(n) (n/ ln n) = 1', 5)

for card in cards.flashcards:
    print("New Card")
    print(card.question)
    print("---")
    print(card.answer)
    