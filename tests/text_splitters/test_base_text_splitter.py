import pytest
from chunkipy.text_splitters.base_text_splitter import BaseTextSplitter

class DummyTextSplitter(BaseTextSplitter):
    def _split(self, text: str) -> list[str]:
        # Simple splitter for testing: split by spaces
        return text.split()

class TestBaseTextSplitter:
    def test_split_valid_text(self):
        splitter = DummyTextSplitter()
        text = "Hello world from chunkipy"
        result = splitter.split(text)
        assert result == ["Hello", "world", "from", "chunkipy"]

    @pytest.mark.parametrize("invalid_text", [None, 123, 12.5, [], {}, object()])
    def test_split_invalid_type_raises(self, invalid_text):
        splitter = DummyTextSplitter()
        with pytest.raises(TypeError, match="Text must be a non-empty string"):
            splitter.split(invalid_text)

    @pytest.mark.parametrize("empty_text", ["", "   ", "\n\t"])
    def test_split_empty_or_whitespace_raises(self, empty_text):
        splitter = DummyTextSplitter()
        with pytest.raises(ValueError, match="Text cannot be empty or whitespace only"):
            splitter.split(empty_text)

    def test_base_text_splitter_split_not_implemented(self):
        class IncompleteSplitter(BaseTextSplitter):
            pass
        with pytest.raises(TypeError):
            IncompleteSplitter()

    def test_base_text_splitter_split_method_raises_not_implemented(self):
        class NotImplementedSplitter(BaseTextSplitter):
            def _split(self, text: str) -> list[str]:
                return super()._split(text)
        splitter = NotImplementedSplitter()
        with pytest.raises(NotImplementedError, match="Subclasses must implement the split method"):
            splitter.split("some text")
