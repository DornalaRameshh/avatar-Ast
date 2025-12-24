"""
Document Processing Service
Handles loading, chunking, and metadata extraction from various document formats
"""

import os
import re
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime
import hashlib

from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from backend.config.settings import settings
from backend.utils.logger import logger


class Document:
    """Represents a processed document chunk"""
    
    def __init__(
        self,
        content: str,
        metadata: Dict[str, Any],
        chunk_id: Optional[str] = None
    ):
        self.content = content
        self.metadata = metadata
        self.chunk_id = chunk_id or self._generate_chunk_id()
    
    def _generate_chunk_id(self) -> str:
        """Generate unique chunk ID based on content hash"""
        content_hash = hashlib.md5(self.content.encode()).hexdigest()
        return f"chunk_{content_hash[:16]}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert document to dictionary"""
        return {
            "chunk_id": self.chunk_id,
            "content": self.content,
            "metadata": self.metadata
        }


class DocumentProcessor:
    """
    Process documents for RAG pipeline
    - Load from various formats (PDF, TXT, MD)
    - Chunk with overlap
    - Add metadata
    - Validate output
    """
    
    def __init__(
        self,
        chunk_size: int = None,
        chunk_overlap: int = None,
        knowledge_path: str = None
    ):
        self.chunk_size = chunk_size or settings.chunk_size
        self.chunk_overlap = chunk_overlap or settings.chunk_overlap
        self.knowledge_path = Path(knowledge_path or settings.knowledge_path)
        
        # Initialize text splitter
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        
        logger.info(
            f"DocumentProcessor initialized with chunk_size={self.chunk_size}, "
            f"chunk_overlap={self.chunk_overlap}"
        )
    
    def load_pdf(self, file_path: Path) -> str:
        """
        Load PDF and extract text
        
        Args:
            file_path: Path to PDF file
            
        Returns:
            Extracted text content
        """
        try:
            logger.info(f"Loading PDF: {file_path}")
            reader = PdfReader(str(file_path))
            
            text_content = []
            for page_num, page in enumerate(reader.pages, 1):
                text = page.extract_text()
                if text.strip():
                    text_content.append(text)
                    logger.debug(f"Extracted page {page_num}: {len(text)} chars")
            
            full_text = "\n\n".join(text_content)
            logger.info(
                f"Successfully loaded PDF: {file_path.name} "
                f"({len(reader.pages)} pages, {len(full_text)} chars)"
            )
            
            return full_text
            
        except Exception as e:
            logger.error(f"Error loading PDF {file_path}: {str(e)}")
            raise
    
    def load_markdown(self, file_path: Path) -> str:
        """
        Load Markdown file
        
        Args:
            file_path: Path to Markdown file
            
        Returns:
            File content
        """
        try:
            logger.info(f"Loading Markdown: {file_path}")
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            logger.info(f"Successfully loaded Markdown: {file_path.name} ({len(content)} chars)")
            return content
            
        except Exception as e:
            logger.error(f"Error loading Markdown {file_path}: {str(e)}")
            raise
    
    def load_text(self, file_path: Path) -> str:
        """
        Load plain text file
        
        Args:
            file_path: Path to text file
            
        Returns:
            File content
        """
        try:
            logger.info(f"Loading text file: {file_path}")
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            logger.info(f"Successfully loaded text: {file_path.name} ({len(content)} chars)")
            return content
            
        except Exception as e:
            logger.error(f"Error loading text file {file_path}: {str(e)}")
            raise
    
    def load_document(self, file_path: Path) -> str:
        """
        Load document based on file extension
        
        Args:
            file_path: Path to document
            
        Returns:
            Document content
        """
        file_path = Path(file_path)
        extension = file_path.suffix.lower()
        
        if extension == '.pdf':
            return self.load_pdf(file_path)
        elif extension == '.md':
            return self.load_markdown(file_path)
        elif extension in ['.txt', '.text']:
            return self.load_text(file_path)
        else:
            raise ValueError(f"Unsupported file format: {extension}")
    
    def chunk_text(self, text: str) -> List[str]:
        """
        Split text into chunks with overlap
        
        Args:
            text: Input text
            
        Returns:
            List of text chunks
        """
        chunks = self.text_splitter.split_text(text)
        logger.info(f"Split text into {len(chunks)} chunks")
        return chunks
    
    def extract_metadata(
        self,
        file_path: Path,
        chunk_index: int,
        total_chunks: int
    ) -> Dict[str, Any]:
        """
        Extract metadata for a document chunk
        
        Args:
            file_path: Source file path
            chunk_index: Index of current chunk
            total_chunks: Total number of chunks
            
        Returns:
            Metadata dictionary
        """
        # Determine category from file location or name
        category = "general"
        if "policy" in str(file_path).lower():
            category = "policy"
        elif "faq" in str(file_path).lower():
            category = "faq"
        elif "guide" in str(file_path).lower() or "user" in str(file_path).lower():
            category = "guide"
        elif "workflow" in str(file_path).lower():
            category = "workflow"
        
        metadata = {
            "source": file_path.name,
            "file_path": str(file_path),
            "chunk_index": chunk_index,
            "total_chunks": total_chunks,
            "category": category,
            "file_type": file_path.suffix.lower(),
            "processed_at": datetime.now().isoformat(),
        }
        
        return metadata
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text
        
        Args:
            text: Input text
            
        Returns:
            Cleaned text
        """
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters that might cause issues
        text = text.replace('\x00', '')
        
        # Normalize line breaks
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        
        # Remove multiple consecutive newlines
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        return text.strip()
    
    def process_document(self, file_path: Path) -> List[Document]:
        """
        Process a single document into chunks with metadata
        
        Args:
            file_path: Path to document
            
        Returns:
            List of Document objects
        """
        try:
            logger.info(f"Processing document: {file_path}")
            
            # Load document content
            content = self.load_document(file_path)
            
            # Clean text
            content = self.clean_text(content)
            
            # Split into chunks
            chunks = self.chunk_text(content)
            
            # Create Document objects with metadata
            documents = []
            for i, chunk in enumerate(chunks):
                metadata = self.extract_metadata(file_path, i, len(chunks))
                doc = Document(content=chunk, metadata=metadata)
                documents.append(doc)
            
            logger.info(
                f"Successfully processed {file_path.name}: "
                f"{len(documents)} chunks created"
            )
            
            return documents
            
        except Exception as e:
            logger.error(f"Error processing document {file_path}: {str(e)}")
            raise
    
    def process_directory(self, directory: Path = None) -> List[Document]:
        """
        Process all documents in a directory
        
        Args:
            directory: Directory path (defaults to knowledge_path)
            
        Returns:
            List of all processed Document objects
        """
        directory = Path(directory or self.knowledge_path)
        
        logger.info(f"Processing all documents in: {directory}")
        
        all_documents = []
        supported_extensions = ['.pdf', '.md', '.txt']
        
        # Find all supported files
        files_to_process = []
        for ext in supported_extensions:
            files_to_process.extend(directory.rglob(f'*{ext}'))
        
        # Exclude processed directory
        files_to_process = [
            f for f in files_to_process 
            if 'processed' not in str(f)
        ]
        
        logger.info(f"Found {len(files_to_process)} files to process")
        
        # Process each file
        for file_path in files_to_process:
            try:
                documents = self.process_document(file_path)
                all_documents.extend(documents)
            except Exception as e:
                logger.error(f"Failed to process {file_path}: {str(e)}")
                continue
        
        logger.info(
            f"Processed {len(files_to_process)} files, "
            f"created {len(all_documents)} total chunks"
        )
        
        return all_documents
    
    def validate_chunks(self, documents: List[Document]) -> bool:
        """
        Validate processed document chunks
        
        Args:
            documents: List of Document objects
            
        Returns:
            True if validation passes
        """
        logger.info(f"Validating {len(documents)} chunks...")
        
        issues = []
        
        for i, doc in enumerate(documents):
            # Check content length
            if len(doc.content) < 50:
                issues.append(f"Chunk {i} too short: {len(doc.content)} chars")
            
            if len(doc.content) > self.chunk_size * 2:
                issues.append(f"Chunk {i} too long: {len(doc.content)} chars")
            
            # Check metadata
            required_fields = ['source', 'category', 'chunk_index']
            for field in required_fields:
                if field not in doc.metadata:
                    issues.append(f"Chunk {i} missing metadata: {field}")
        
        if issues:
            logger.warning(f"Validation found {len(issues)} issues:")
            for issue in issues[:10]:  # Log first 10 issues
                logger.warning(f"  - {issue}")
            return False
        
        logger.info("[OK] All chunks validated successfully")
        return True
    
    def get_statistics(self, documents: List[Document]) -> Dict[str, Any]:
        """
        Get statistics about processed documents
        
        Args:
            documents: List of Document objects
            
        Returns:
            Statistics dictionary
        """
        if not documents:
            return {"total_chunks": 0}
        
        categories = {}
        sources = {}
        
        for doc in documents:
            # Count by category
            category = doc.metadata.get('category', 'unknown')
            categories[category] = categories.get(category, 0) + 1
            
            # Count by source
            source = doc.metadata.get('source', 'unknown')
            sources[source] = sources.get(source, 0) + 1
        
        stats = {
            "total_chunks": len(documents),
            "total_characters": sum(len(doc.content) for doc in documents),
            "avg_chunk_size": sum(len(doc.content) for doc in documents) / len(documents),
            "categories": categories,
            "sources": sources,
            "chunk_size_config": self.chunk_size,
            "chunk_overlap_config": self.chunk_overlap
        }
        
        return stats
