# Tries

A trie stores words as a tree of letters, so words that start the same way
share their first steps. It is worth learning because autocomplete, spell
checkers and command completion all ask about prefixes, and a plain list makes
you look at every word to answer.

## Goals

- build a tree out of nested dicts
- mark where a word ends
- walk a prefix and look at what is below it
- store extra information on the way down

## Order

1. `01_nested_dicts.py`
2. Problems, in this order: implement_trie_prefix_tree,
   design_add_and_search_words_data_structure, word_search_ii
