import sys
from pathlib import Path

__path__ = [str(Path(__file__).resolve().parent)]
for p in sys.path:
    if p and ("site-packages" in p or "dist-packages" in p):
        candidate = Path(p) / "defog" / "llm"
        if candidate.is_dir():
            __path__.append(str(candidate))
            break

from .utils import chat_async, LLMResponse
from .pdf_processor import (
    PDFAnalysisInput,
    ClaudePDFProcessor,
    OpenAIPDFProcessor,
)
from .pdf_data_extractor import PDFDataExtractor, extract_pdf_data
from .image_data_extractor import ImageDataExtractor, extract_image_data
from .html_data_extractor import HTMLDataExtractor, extract_html_data
from .text_data_extractor import TextDataExtractor, extract_text_data
from .orchestrator import (
    AgentOrchestrator,
    Agent,
    SubAgentTask,
    SubAgentResult,
    ExecutionMode,
)

__all__ = [
    "chat_async",
    "LLMResponse",
    "PDFAnalysisInput",
    "ClaudePDFProcessor",
    "OpenAIPDFProcessor",
    "PDFDataExtractor",
    "extract_pdf_data",
    "ImageDataExtractor",
    "extract_image_data",
    "HTMLDataExtractor",
    "extract_html_data",
    "TextDataExtractor",
    "extract_text_data",
    "AgentOrchestrator",
    "Agent",
    "SubAgentTask",
    "SubAgentResult",
    "ExecutionMode",
]
