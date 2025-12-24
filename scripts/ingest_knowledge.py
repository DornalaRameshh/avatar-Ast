#!/usr/bin/env python3
"""
Knowledge Base Ingestion Script
Process documents and populate ChromaDB vector store
"""

import sys
import argparse
from pathlib import Path
from typing import List
import json

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from backend.services.document_processor import DocumentProcessor, Document
from backend.services.vector_store import VectorStore
from backend.utils.logger import logger
from backend.config.settings import settings


def ingest_documents(
    knowledge_path: str = None,
    clear_existing: bool = False,
    dry_run: bool = False
) -> None:
    """
    Main ingestion function
    
    Args:
        knowledge_path: Path to knowledge base directory
        clear_existing: Whether to clear existing collection
        dry_run: If True, process but don't store
    """
    try:
        logger.info("=" * 60)
        logger.info("KNOWLEDGE BASE INGESTION STARTING")
        logger.info("=" * 60)
        
        # Initialize services
        logger.info("\n📁 Initializing Document Processor...")
        doc_processor = DocumentProcessor(knowledge_path=knowledge_path)
        
        logger.info("\n🗄️  Initializing Vector Store...")
        vector_store = VectorStore()
        
        # Clear existing if requested
        if clear_existing and not dry_run:
            logger.info("\n🗑️  Clearing existing collection...")
            vector_store.clear_collection()
        
        # Process documents
        logger.info("\n📄 Processing documents...")
        documents = doc_processor.process_directory()
        
        if not documents:
            logger.error("❌ No documents found to process!")
            return
        
        # Validate chunks
        logger.info("\n✅ Validating chunks...")
        is_valid = doc_processor.validate_chunks(documents)
        
        if not is_valid:
            logger.warning("⚠️  Validation issues found, but continuing...")
        
        # Get statistics
        logger.info("\n📊 Document Statistics:")
        stats = doc_processor.get_statistics(documents)
        for key, value in stats.items():
            if isinstance(value, dict):
                logger.info(f"  {key}:")
                for k, v in value.items():
                    logger.info(f"    - {k}: {v}")
            else:
                logger.info(f"  {key}: {value}")
        
        if dry_run:
            logger.info("\n🔍 DRY RUN - Skipping storage")
            logger.info(f"  Would store {len(documents)} chunks")
            return
        
        # Convert to dictionaries for storage
        logger.info("\n💾 Storing documents in vector database...")
        doc_dicts = [doc.to_dict() for doc in documents]
        
        # Add to vector store
        success = vector_store.add_documents(doc_dicts)
        
        if success:
            logger.info("\n✅ INGESTION COMPLETED SUCCESSFULLY")
            
            # Get final statistics
            logger.info("\n📊 Vector Store Statistics:")
            vs_stats = vector_store.get_stats()
            for key, value in vs_stats.items():
                if isinstance(value, dict):
                    logger.info(f"  {key}:")
                    for k, v in value.items():
                        logger.info(f"    - {k}: {v}")
                else:
                    logger.info(f"  {key}: {value}")
            
            # Test search
            logger.info("\n🔍 Testing search functionality...")
            test_queries = [
                "How do I submit a timesheet?",
                "What are the approval rules?",
                "timesheet submission process"
            ]
            
            for query in test_queries:
                logger.info(f"\n  Query: '{query}'")
                results = vector_store.search(query, top_k=3)
                logger.info(f"  Results: {len(results)} found")
                
                if results:
                    top_result = results[0]
                    logger.info(f"    Top result score: {top_result['score']:.4f}")
                    logger.info(f"    Source: {top_result['metadata'].get('source', 'unknown')}")
                    logger.info(f"    Category: {top_result['metadata'].get('category', 'unknown')}")
                    preview = top_result['content'][:150].replace('\n', ' ')
                    logger.info(f"    Preview: {preview}...")
        else:
            logger.error("\n❌ INGESTION FAILED")
        
        logger.info("\n" + "=" * 60)
        
    except Exception as e:
        logger.error(f"\n❌ INGESTION ERROR: {str(e)}", exc_info=True)
        raise


def export_to_json(output_file: str = "knowledge_base.json") -> None:
    """
    Export processed documents to JSON for inspection
    
    Args:
        output_file: Output JSON file path
    """
    try:
        logger.info(f"Exporting knowledge base to {output_file}...")
        
        doc_processor = DocumentProcessor()
        documents = doc_processor.process_directory()
        
        # Convert to serializable format
        data = {
            "total_chunks": len(documents),
            "statistics": doc_processor.get_statistics(documents),
            "documents": [doc.to_dict() for doc in documents]
        }
        
        # Write to file
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        logger.info(f"✓ Exported {len(documents)} chunks to {output_file}")
        
    except Exception as e:
        logger.error(f"Export failed: {str(e)}")
        raise


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Ingest documents into knowledge base"
    )
    
    parser.add_argument(
        '--path',
        type=str,
        default=None,
        help='Path to knowledge base directory'
    )
    
    parser.add_argument(
        '--clear',
        action='store_true',
        help='Clear existing collection before ingesting'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Process documents but do not store'
    )
    
    parser.add_argument(
        '--export',
        type=str,
        default=None,
        help='Export processed documents to JSON file'
    )
    
    args = parser.parse_args()
    
    if args.export:
        export_to_json(args.export)
    else:
        ingest_documents(
            knowledge_path=args.path,
            clear_existing=args.clear,
            dry_run=args.dry_run
        )


if __name__ == "__main__":
    main()
