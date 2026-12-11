import pytest
from typing import List
from chunkipy.text_splitters.semantic.base_semantic_text_splitter import BaseSemanticTextSplitter

class DummySemanticTextSplitter(BaseSemanticTextSplitter):
    # Simple implementation: split by whitespace
    def _split(self, text: str) -> List[str]:
        return text.split()

class TestBaseSemanticTextSplitter:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.splitter = DummySemanticTextSplitter(text_limit=10)

    def test_split_basic(self):
        text = "This is a test"
        result = self.splitter.split(text)
        assert result == ["This", "is", "a", "test"]

    def test_split_empty_string(self):
        text = ""
        with pytest.raises(ValueError):
            self.splitter.split(text)

    def test_split_with_large_text(self):
        text = "word " * 50  # 250 chars, text_limit=10, so text is divided into multiple parts (to control input size for semantic models)
        result = self.splitter.split(text.strip())
        assert all(isinstance(x, str) for x in result)
        assert len(result) == 50

    def test_split_preserves_semantics(self):
        text = "one two three four five six seven eight nine ten eleven"
        result = self.splitter.split(text)
        assert "eleven" in result
        assert result[0] == "one"

    def test_split_with_custom_text_limit(self):
        splitter = DummySemanticTextSplitter(text_limit=5)
        text = "a b c d e f g"
        result = splitter.split(text)
        assert result == ["a", "b", "c", "d", "e", "f", "g"]

    def test_split_raises_on_non_string(self):
        with pytest.raises(TypeError):
            self.splitter.split(12345)

    def test_split_with_long_word(self):
        text = "a " + "x" * 100 + " b"
        result = self.splitter.split(text)
        assert "b" in result
        assert "a" in result
        assert "x" * 100 in result
