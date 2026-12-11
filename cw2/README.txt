COM161 CW2 - Practice solutions (Python 3)
=========================================
Extract the ZIP. Open the cw2 folder in an IDE or terminal. Run each
.py file individually, e.g. python task01a_even_sum.py (or py on Windows).
No third-party packages are needed. Keep the data files with the scripts.
The file paths are relative to the scripts, not the working directory.

Task                              Python file
1A Sum of even numbers            task01a_even_sum.py
1B Filtered average               task01b_filtered_average.py
2  Optometry records              task02_optometry.py
3  Algorithm run times            task03_algorithm_times.py
4  Maximum value                  task04_find_max.py
4B List search (four functions)    task04b_list_search.py
5  Inventory                      task05_inventory.py
5B Unique words and letter tally   task05b_unique_words.py
6A Bank account processing        task06a_bank_accounts.py
6B Pickling                       task06b_pickling.py
7A Book class                     task07a_books.py
7B EBook subclass                 task07b_ebooks.py

Data files: optometry.txt, words.txt, bank_accounts.txt, books.txt.
Task 6B creates bank.dat; an example binary file is also included.
Task 7A appends to books.txt when you choose y. Keep a backup if needed.
Task 7B also includes the optional average, discount and format methods.

Example checks:
1A: input 12 -> 42; input 2 -> 2.
1B: 3, 4, 6, 7, 9 -> count 3, average 6.0; 1, 2, 4, 5, 7 -> no match.
2: average 28.0; Brown 40.0%, Blue/Green/Hazel 20.0% each.
3: smallest n = 81 (80 does not qualify).
4: [7,2,9,4,5] -> 9; [-7,-2,-9] -> -2.
4B: [7,2,9,2,5], target 2 -> True, True, 1, False.
5: add 5 pens, add 3, sell 2 -> 6 pens; reject sale of 7.
5B: 3 unique words; letter o -> 3, z -> 0.
6A: 5015687 -> 24400.00; 5010002 -> 0.00; unknown -> retry.
6B: restored list equals original list, including data types.
7A: four sample books; append a fifth and rerun to see it.
7B: create multiple ebooks; enter n to display the collection.

Implementation choices: missing list target returns -1 for index and
False for Boolean searches; empty maximum raises ValueError. Unique
words use a set; inventory names are lowercased. Bank IDs are strings
and balances floats. EBook file sizes are in MB. Example supported
formats are PDF, EPUB and MOBI. The optional empty average returns None.

These are AI-generated worked examples for practice, not live assessment
questions or independently produced student work. The supplied guidance
allows AI discussion during preparation, but only your own practice
solutions are listed as permitted resources during the PSA, and AI tools
are prohibited during the assessment. Develop and test your own versions
and make sure you can explain and adapt each solution.
