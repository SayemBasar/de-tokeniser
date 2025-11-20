from tokeniser import Tokeniser

def test_tokenises_single_word():
    t = Tokeniser()
    assert t.tokenise("hello") == ["hello"]

def test_tokenises_two_words():
    t = Tokeniser()
    assert t.tokenise("hello world") == ["hello", "world"]

def test_converts_to_lowercase():
    t = Tokeniser()
    assert t.tokenise("Hello WORLD") == ["hello", "world"]

def test_removes_punctuation():
    t = Tokeniser()
    assert t.tokenise("The world says hello to the world.") == [
        "the", "world", "says", "hello", "to", "the", "world"
    ]

def test_counts_tokens():
    my_tokeniser = Tokeniser()
    result = my_tokeniser.count_tokens(["the", "cat", "in", "the", "hat"])
    
    assert result == {
        "the": 2,
        "cat": 1,
        "in": 1,
        "hat": 1
    }
