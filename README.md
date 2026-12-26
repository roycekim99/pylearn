# pylearn: learn Python by running it

pylearn is a Python course made of small files you run on your own computer. It is for anyone who wants to learn Python by typing and trying things, including if you have never used a terminal.

The course is split into numbered chapters. Each chapter is a folder of lesson files. You read a file, run it, watch what it prints, change something and run it again. Every lesson ends with exercises you solve in the same file, and a scoreboard tells you when you are done.

You need Python 3.12 or newer and a text editor. Chapters 00 to 37 need nothing else installed. Some lessons from chapter 38 on use a package, and each of those chapters' READMEs says which one. Without it the lesson still runs and tells you what it skipped. A few chapters are still growing, and the map below says how far they are.

## How to start

If you are new to this, or on a new computer, follow the setup guide: [`00_start_here/SETUP.md`](00_start_here/SETUP.md). It takes a Mac or Windows computer from nothing to Python, VS Code and your first lesson. After that, [`00_start_here/AI_INSTRUCTOR.md`](00_start_here/AI_INSTRUCTOR.md) shows you how to set up Claude in VS Code as your instructor, which is optional and needs a paid account.

If you already have Python, get the course and run your first lesson, which checks your setup:

```bash
git clone https://github.com/roycekim99/pylearn.git
cd pylearn
python3 learn.py 00 1
```

On Windows, type `python` or `py` where you see `python3`.

> **Python version matters.** The lessons use 3.12+ syntax. `learn.py` will
> re-launch itself under `python3.12`/`python3.13` if your default `python3` is
> older, and both the runner and `toolkit.py` stop with a clear message if no
> supported interpreter is found. On macOS: `brew install python@3.13`.

## Commands

Run these from inside the `pylearn` folder:

```bash
python3 learn.py            # list chapters
python3 learn.py 01         # list lessons in chapter 01
python3 learn.py 01 1       # run lesson 1, then read 01_basics/01_hello_variables.py alongside it
python3 learn.py 01 all     # run every lesson in the chapter
python3 learn.py next       # first unsolved lesson of the main quest
python3 learn.py progress   # scoreboard for the whole course
```

`next` and `progress` run lessons quietly to read their scoreboards. A lesson
that crashes before its scoreboard prints, or runs longer than 30 seconds,
counts as one unfinished exercise, so `next` stops there and runs it for you.

To run a lesson file directly (without the runner) do it from this folder:

```bash
PYTHONPATH=. python3 03_collections/02_dicts.py
```

## Interview problems (side quest)

All of these are optional. The main quest does not depend on any of them.

Writing a function that is correct on the example is the easy part. These
problems make you handle the empty list, the duplicate and the very large
input, which is where real code breaks. There are 150 of them. The 75 in
chapters 03 to 36 are the Blind 75, the ones to do first. The 75 in chapter 37
are the rest of the NeetCode 150.

```bash
python3 learn.py problems             # every problem, [x] when you solved it
python3 learn.py problems 03          # the problems in chapter 03
python3 learn.py test 03 two_sum      # run your tests for one problem
python3 learn.py solution 03 two_sum  # print the worked solution (spoiler)
```

Each problem is one file in the chapter's `problems/` folder. Read the
statement, replace `todo()`, and run the tests until they all pass. Some tests
use a large input with a time limit, so a slow answer fails and says so.
`python3 learn.py progress` counts the problems you solved after the lesson
scores. It and `problems` give each problem 10 seconds, and one that is still
running after that (a stuck loop, a long `sleep`) counts as unsolved. The number
in each title is the LeetCode number, if you want to read the original.

The worked solutions are in each chapter's `solutions/` folder. Try for 20
minutes before you print one.

## How to work a lesson

1. Open the `.py` file in your editor and read it top to bottom. The comments
   are the textbook.
2. Run it. Match each printed line to the code that produced it. Lines that
   start with `>` are the lesson's own statements, echoed as they run, so the
   output reads like a transcript (`PYLEARN_ECHO=0` turns that off).
3. Break it. Change a value, add a `demo("...")`, re-run. Curiosity is the point.
4. Scroll to `EXERCISES`. Replace each `todo()` with your code. Re-run until the
   scoreboard says all passing.
5. Stuck? Some chapters have `_solutions.md`. Try for 15 minutes first.

## The map

The course has a main quest and a side quest. The main quest is chapters 00 to
20 and then 38 to 49, and `python3 learn.py next` follows it. The side quest is
chapters 21 to 37, interview practice you can do whenever you like or not at all.

### Main quest

| Chapter | Theme | You will be able to |
|---|---|---|
| 00 | Start here | set up your computer, run lessons, read the runner, know the tools |
| 01 | Basics | variables, numbers, strings, input/output |
| 02 | Control flow | if/elif, loops, `match`, loop `else` |
| 03 | Collections | list/tuple/dict/set, slicing, comprehensions, unpacking |
| 04 | Functions | args/kwargs, scope, closures, lambdas, recursion |
| 05 | Strings & text | methods, formatting, regex, bytes vs str |
| 06 | Files & I/O | pathlib, json, csv, `with`, encodings |
| 07 | Errors | exceptions, custom errors, EAFP, tracebacks *(2 lessons so far)* |
| 08 | Modules & packages | imports, `__main__`, venv, pip, pyproject |
| 09 | OOP | classes, dunders, properties, dataclasses, ABCs *(4 of 6 lessons written)* |
| 10 | Iterators & generators | the iterator protocol, `yield`, lazy pipelines |
| 11 | Functional tools | map/filter, functools, partial, caching |
| 12 | Decorators & context managers | write your own, with arguments, stacking |
| 13 | Typing | hints, generics, Protocol, TypedDict, mypy |
| 14 | Stdlib tour | collections, itertools, datetime, enum, logging, argparse |
| 15 | Testing | pytest, doctest, mocking, test design |
| 16 | Concurrency | threads, processes, asyncio, the GIL |
| 17 | Metaprogramming | descriptors, metaclasses, introspection, `__getattr__` |
| 18 | Performance | timeit, cProfile, memory, when to reach for C |
| 19 | Idioms & hacks | the tricks experienced Pythonistas actually use |
| 20 | Capstone | build a small server monitor CLI, step by step *(1 lesson written)* |
| 38 | HTTP and JSON APIs | call an API, handle errors, retries and paging |
| 39 | Command line tools | subcommands, streams, exit codes, testable `main` |
| 40 | Async and httpx | run requests together, with limits and timeouts |
| 41 | FastAPI | typed routes, validation, dependencies |
| 42 | SQL and Postgres | queries, safe parameters, transactions, indexes |
| 43 | Redis | expiry, caches, rate limits, queues |
| 44 | LLM APIs and tool use | messages, tools, the agent loop |
| 45 | Embeddings with numpy | cosine similarity, search over chunks |
| 46 | Logging and OpenTelemetry | JSON logs, request ids, spans |
| 47 | Packaging with Docker | pyproject, Dockerfile, settings and health |
| 48 | Your first MCP server | tools over stdio, a client, Claude Desktop config |
| 49 | A simple RAG system | chunk, embed, store, retrieve, answer with sources |

Chapters 00 to 08 are the basics. Do them in order. After that, pick the chapters
you need. Chapter 20 is a project that uses what you learned. Chapters 38 to 49
are the FDE track: the Python a forward deployed engineer uses to build and run
services around a model. Each chapter's README says which goal of the FDE
roadmap it feeds.

### Side quest (optional)

Chapters 21 to 36 teach the patterns interview problems use, and 37 is 75 more
problems with no lessons.

| Chapter | Theme | You will be able to |
|---|---|---|
| 21 | Two pointers | walk a list from both ends |
| 22 | Sliding window | scan a moving range of a list or string |
| 23 | Stacks | match and undo with last in, first out |
| 24 | Binary search | halve the search space |
| 25 | Linked lists | rewire nodes |
| 26 | Trees | walk trees by depth and by level |
| 27 | Heaps | keep the smallest item at hand with `heapq` |
| 28 | Backtracking | try a choice, then undo it |
| 29 | Tries | store words by their shared prefixes |
| 30 | Graphs | search with BFS and DFS |
| 31 | Dynamic programming, one dimension | reuse smaller answers |
| 32 | Dynamic programming, two dimensions | fill a table |
| 33 | Greedy | make the local choice and know when that is safe |
| 34 | Intervals | sort and merge ranges |
| 35 | Bit manipulation | work with the bits of an int |
| 36 | Math and geometry | move around a grid |
| 37 | Challenge | solve 75 more with no lessons |

### Where the required problems are

| Chapter | Problems |
|---|---|
| 03_collections | contains_duplicate, two_sum, group_anagrams, product_of_array_except_self, longest_consecutive_sequence |
| 05_strings_and_text | valid_anagram, valid_palindrome, encode_and_decode_strings |
| 14_stdlib_tour | top_k_frequent_elements |
| 21_two_pointers | three_sum, container_with_most_water |
| 22_sliding_window | best_time_to_buy_and_sell_stock, longest_substring_without_repeating_characters, longest_repeating_character_replacement, minimum_window_substring |
| 23_stack | valid_parentheses |
| 24_binary_search | find_minimum_in_rotated_sorted_array, search_in_rotated_sorted_array |
| 25_linked_lists | reverse_linked_list, merge_two_sorted_lists, reorder_list, remove_nth_node_from_end_of_list, linked_list_cycle, merge_k_sorted_lists |
| 26_trees | invert_binary_tree, maximum_depth_of_binary_tree, same_tree, subtree_of_another_tree, lowest_common_ancestor_of_a_binary_search_tree, binary_tree_level_order_traversal, validate_binary_search_tree, kth_smallest_element_in_a_bst, construct_binary_tree_from_preorder_and_inorder_traversal, binary_tree_maximum_path_sum, serialize_and_deserialize_binary_tree |
| 27_heaps | find_median_from_data_stream |
| 28_backtracking | combination_sum, word_search |
| 29_tries | implement_trie_prefix_tree, design_add_and_search_words_data_structure, word_search_ii |
| 30_graphs | number_of_islands, clone_graph, pacific_atlantic_water_flow, course_schedule, number_of_connected_components_in_an_undirected_graph, graph_valid_tree, alien_dictionary |
| 31_dynamic_programming_1d | climbing_stairs, house_robber, house_robber_ii, longest_palindromic_substring, palindromic_substrings, decode_ways, coin_change, maximum_product_subarray, word_break, longest_increasing_subsequence |
| 32_dynamic_programming_2d | unique_paths, longest_common_subsequence |
| 33_greedy | maximum_subarray, jump_game |
| 34_intervals | insert_interval, merge_intervals, non_overlapping_intervals, meeting_rooms, meeting_rooms_ii |
| 35_bit_manipulation | number_of_1_bits, counting_bits, reverse_bits, missing_number, sum_of_two_integers |
| 36_math_and_geometry | rotate_image, spiral_matrix, set_matrix_zeroes |

## Running the course's own tests

`python3.12 -m unittest` (or any newer Python) checks that every worked
solution passes its problem's tests, and runs the other tests in `tests/`,
such as the checks on the lessons from chapter 38 up. Three checks are plain
scripts that you run on their own. The last one needs the optional packages of
chapters 38 and up (the `pip install` line in `.gitea/workflows/test.yml`),
because skipped checks leave its exercise total short:

```bash
python3 tests/test_public_safe.py    # no private details in tracked files
python3 tests/test_new_chapters.py   # chapters 10, 16 and 19
python3 tests/test_setup_lesson.py   # setup lesson and course counts
```

## Adding your own lessons

Want to add a lesson on something you just learned? Follow `STYLE.md` and drop a
new `NN_name.py` into the right chapter. The runner picks it up automatically.

## License

The course is under the MIT license. You can use, change and share it as long as you keep the copyright notice. The full text is in [`LICENSE`](LICENSE).
