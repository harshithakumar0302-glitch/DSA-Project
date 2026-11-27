
class TrieNode:
    def __init__(self):
        
        self.children = {}

        
        self.is_end_of_word = False
        self.values = []


class Trie:

    def __init__(self):
        self.root = TrieNode()

    
    def insert(self, word, value):

        word = word.strip().casefold()

        if not word:
            return

        current = self.root

        for character in word:

            if character not in current.children:
                current.children[character] = TrieNode()

            current = current.children[character]

        current.is_end_of_word = True

        
        entry = (word, value)

        if entry not in current.values:
            current.values.append(entry)

    
    def _find_prefix_node(self, prefix):

        current = self.root

        for character in prefix:

            if character not in current.children:
                return None

            current = current.children[character]

        return current

   
    def _collect_words(self, node, results, limit):

        if limit is not None and len(results) >= limit:
            return

        if node.is_end_of_word:

            for entry in node.values:

                results.append(entry)

                if limit is not None and len(results) >= limit:
                    return

        for character in sorted(node.children):

            self._collect_words(
                node.children[character],
                results,
                limit
            )

            if limit is not None and len(results) >= limit:
                return

    
    def search(self, prefix, limit=10):

        prefix = prefix.strip().casefold()

        if not prefix:
            return []

        if limit is not None and limit <= 0:
            return []

        prefix_node = self._find_prefix_node(prefix)

        if prefix_node is None:
            return []

        results = []

        self._collect_words(prefix_node, results, limit)

        return results

   
    def starts_with(self, prefix):

        prefix = prefix.strip().casefold()

        if not prefix:
            return False

        return self._find_prefix_node(prefix) is not None

   
    def delete(self, word, value):

        word = word.strip().casefold()

        if not word:
            return False

        current = self.root
        path = []

        for character in word:

            if character not in current.children:
                return False

            path.append((current, character))
            current = current.children[character]

        entry = (word, value)

        if entry not in current.values:
            return False

        current.values.remove(entry)

        if not current.values:
            current.is_end_of_word = False

        
        for parent, character in reversed(path):

            child = parent.children[character]

            if child.children or child.is_end_of_word:
                break

            del parent.children[character]

        return True



if __name__ == "__main__":

    trie = Trie()

    
    trie.insert("tarika", 1)
    trie.insert("tarun", 2)
    trie.insert("tanvi", 3)
    trie.insert("rahul", 4)
    trie.insert("rakesh", 5)

    print("\nUniSphere STUDENT SEARCH")

    print("\nSearch prefix 'ta':")
    print(trie.search("ta"))

    print("\nSearch prefix 'tar':")
    print(trie.search("tar"))

    print("\nSearch prefix 'ra':")
    print(trie.search("ra"))

    print("\nCheck prefix 'tan':")
    print(trie.starts_with("tan"))

    print("\nCheck prefix 'xyz':")
    print(trie.starts_with("xyz"))

    print("\nDelete tarun:")
    print(trie.delete("tarun", 2))

    print("\nSearch prefix 'ta' after deletion:")
    print(trie.search("ta"))
