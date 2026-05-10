import numpy as np
first = True

a = np.float64(input("enter starting term: "))
s = input("save results to file? (y/n) ")

true_numbers = []
false_numbers = []  # one number is enough to disprove the conjecture, so we only need to store one false number if it exists

while True:
    if first == True:
        a = a.astype(np.float64)
        first = False
    else:
        a = a+1
    n = a
    origin = a
    terms = 0
    evens = 0
    odds = 0
    cache = []  # this will store the numbers we have already seen in this sequence to detect loops that do not include 1
    # if the same number appears twice in the same sequence, then we have a loop that does not include 1, and the conjecture does not hold
    # because of this, holding the conjecture and not holding the conjecture are mutually exclusive, so numbers here if the seed reaches 1 is added to the true_numbers list, and if it reaches a loop that does not include 1, it is added to the false_numbers list
    
    if a == 0:
        print("0 is not a valid term.")
        break

    while n != 1:

        if n % 2 == 0:
            n = n / 2
            evens = evens + 1
        elif n % 2 != 0:
            n = (3*n) + 1
            odds = odds + 1

        if n not in cache:
            cache.append(n)
        else:
            Warning("the conjecture does not hold for " + str(origin) + " because it entered a loop that does not include 1.")
            if origin not in false_numbers:
                false_numbers.append(origin)
                false_numbers.append(cache[cache.index(n)])
            if s == "y":
                np.savez("collatz_results.npz", true_numbers=np.array(true_numbers), false_numbers=np.array(false_numbers))
            break
        terms = terms + 1
        print(n)

        if n == 1:
            print("the conjecture holds for " + str(origin) + " and it took " + str(terms) + " terms to reach 1.")
            print("there were " + str(evens) + " even numbers and " + str(odds) + " odd numbers.")
            if origin not in true_numbers:
                true_numbers.append(origin)
            if s == "y":
                np.savez("collatz_results.npz", true_numbers=np.array(true_numbers), false_numbers=np.array(false_numbers))
            break
        elif n in true_numbers:
            print("the conjecture holds for " + str(origin) + " because it reached a number that has already been proven to reach 1.")
            if origin not in true_numbers:
                true_numbers.append(origin)
            if s == "y":
                np.savez("collatz_results.npz", true_numbers=np.array(true_numbers), false_numbers=np.array(false_numbers))
            break
        elif n in false_numbers:
            print("the conjecture does not hold for " + str(origin) + " because it reached a number that has already been proven to not reach 1.")
            if origin not in false_numbers:
                false_numbers.append(origin)
            if s == "y":
                np.savez("collatz_results.npz", true_numbers=np.array(true_numbers), false_numbers=np.array(false_numbers))
            break
        elif n == float('inf'):
            print("the conjecture does not hold for " + str(origin) + " because it blows up to infinity.")
            if origin not in false_numbers:
                false_numbers.append(origin)
            if s == "y":
                np.savez("collatz_results.npz", true_numbers=np.array(true_numbers), false_numbers=np.array(false_numbers))
            break

