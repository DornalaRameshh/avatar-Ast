"""
Vector Store Service
Manages ChromaDB for document storage and retrieval
"""

from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings as ChromaSettings
from backend.config.settings import settings
from backend.utils.logger import logger
from backend.services.embedding_service import EmbeddingService


class VectorStore:
    """
    Vector database for storing and retrieving document embeddings
    Uses ChromaDB for persistent storage
    """
    
    def __init__(
        self,
        collection_name: str = "timesheet_knowledge",
        persist_directory: str = None
    ):
        self.collection_name = collection_name
        self.persist_directory = persist_directory or settings.chroma_db_path
        self.embedding_service = EmbeddingService()
        
        logger.info(f"Initializing VectorStore: {self.collection_name}")
        logger.info(f"Persist directory: {self.persist_directory}")
        
        try:
            # Initialize ChromaDB client
            self.client = chromadb.PersistentClient(
                path=self.persist_directory,
                settings=ChromaSettings(
                    anonymized_telemetry=False,
                    allow_reset=True
                )
            )
            
            # Get or create collection
            self.collection = self.client.get_or_create_collection(
                name=self.collection_name,
                metadata={
                    "hnsw:space": "cosine",
                    "description": "Timesheet application knowledge base"
                }
            )
            
            logger.info(f"[OK] VectorStore initialized: {self.collection_name}")
            logger.info(f"  Collection count: {self.collection.count()}")
            
        except Exception as e:
            logger.error(f"Failed to initialize VectorStore: {str(e)}")
            raise
    
    def add_documents(
        self,
        documents: List[Dict[str, Any]],
        generate_embeddings: bool = True
    ) -> bool:
        """
        Add documents to the vector store
        
        Args:
            documents: List of document dictionaries with 'chunk_id', 'content', 'metadata'
            generate_embeddings: Whether to generate embeddings (default: True)
            
        Returns:
            Success status
        """
        try:
            if not documents:
                logger.warning("No documents to add")
                return False
            
            logger.info(f"Adding {len(documents)} documents to VectorStore...")
            
            # Extract data
            ids = [doc['chunk_id'] for doc in documents]
            texts = [doc['content'] for doc in documents]
            metadatas = [doc['metadata'] for doc in documents]
            
            # Generate embeddings if needed
            if generate_embeddings:
                logger.info("Generating embeddings...")
                embeddings = self.embedding_service.embed_texts(texts)
            else:
                embeddings = None
            
            # Add to collection
            self.collection.add(
                ids=ids,
                documents=texts,
                metadatas=metadatas,
                embeddings=embeddings
            )
            
            logger.info(f"[OK] Successfully added {len(documents)} documents")
            logger.info(f"  Total documents in collection: {self.collection.count()}")
            
            return True
            
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
            raise
    
    def search(
        self,
        query: str,
        top_k: int = None,
        filter_metadata: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Search for relevant documents
        
        Args:
            query: Search query text
            top_k: Number of results to return
            filter_metadata: Optional metadata filters
            
        Returns:
            List of search results with documents and metadata
        """
        try:
            top_k = top_k or settings.top_k_results
            
            logger.info(f"Searching for: '{query}' (top_k={top_k})")
            
            # Generate query embedding
            query_embedding = self.embedding_service.embed_query(query)
            
            # Prepare where clause
            where = filter_metadata if filter_metadata else None
            
            # Search
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k,
                where=where,
                include=["documents", "metadatas", "distances"]
            )
            
            # Format results
            formatted_results = []
            if results['ids'] and results['ids'][0]:
                for i in range(len(results['ids'][0])):
                    formatted_results.append({
                        'id': results['ids'][0][i],
                        'content': results['documents'][0][i],
                        'metadata': results['metadatas'][0][i],
                        'distance': results['distances'][0][i],
                        'score': 1 - results['distances'][0][i]  # Convert distance to similarity
                    })
            
            logger.info(f"[OK] Found {len(formatted_results)} results")
            
            return formatted_results
            
        except Exception as e:
            logger.error(f"Error searching: {str(e)}")
            raise
    
    def search_by_metadata(
        self,
        metadata_filter: Dict[str, Any],
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Search documents by metadata only
        
        Args:
            metadata_filter: Metadata filter conditions
            limit: Maximum number of results
            
        Returns:
            List of matching documents
        """
        try:
            logger.info(f"Searching by metadata: {metadata_filter}")
            
            results = self.collection.get(
                where=metadata_filter,
                limit=limit,
                include=["documents", "metadatas"]
            )
            
            formatted_results = []
            if results['ids']:
                for i in range(len(results['ids'])):
                    formatted_results.append({
                        'id': results['ids'][i],
                        'content': results['documents'][i],
                        'metadata': results['metadatas'][i]
                    })
            
            logger.info(f"[OK] Found {len(formatted_results)} results")
            
            return formatted_results
            
        except Exception as e:
            logger.error(f"Error searching by metadata: {str(e)}")
            raise
    
    def get_document(self, document_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a specific document by ID
        
        Args:
            document_id: Document chunk ID
            
        Returns:
            Document data or None
        """
        try:
            results = self.collection.get(
                ids=[document_id],
                include=["documents", "metadatas"]
            )
            
            if results['ids']:
                return {
                    'id': results['ids'][0],
                    'content': results['documents'][0],
                    'metadata': results['metadatas'][0]
                }
            
            return None
            
        except Exception as e:
            logger.error(f"Error retrieving document: {str(e)}")
            raise
    
    def delete_documents(self, document_ids: List[str]) -> bool:
        """
        Delete documents from the collection
        
        Args:
            document_ids: List of document IDs to delete
            
        Returns:
            Success status
        """
        try:
            logger.info(f"Deleting {len(document_ids)} documents...")
            
            self.collection.delete(ids=document_ids)
            
            logger.info("[OK] Documents deleted successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error deleting documents: {str(e)}")
            raise
    
    def clear_collection(self) -> bool:
        """
        Clear all documents from the collection
        
        Returns:
            Success status
        """
        try:
            logger.warning(f"Clearing collection: {self.collection_name}")
            
            # Delete the collection
            self.client.delete_collection(name=self.collection_name)
            
            # Recreate empty collection
            self.collection = self.client.get_or_create_collection(
                name=self.collection_name,
                metadata={
                    "hnsw:space": "cosine",
                    "description": "Timesheet application knowledge base"
                }
            )
            
            logger.info("[OK] Collection cleared successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error clearing collection: {str(e)}")
            raise
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about the vector store
        
        Returns:
            Statistics dictionary
        """
        try:
            count = self.collection.count()
            
            # Get sample of documents to analyze categories
            sample = self.collection.get(
                limit=min(1000, count),
                include=["metadatas"]
            )
            
            categories = {}
            sources = {}
            
            if sample['metadatas']:
                for metadata in sample['metadatas']:
                    cat = metadata.get('category', 'unknown')
                    categories[cat] = categories.get(cat, 0) + 1
                    
                    src = metadata.get('source', 'unknown')
                    sources[src] = sources.get(src, 0) + 1
            
            stats = {
                "collection_name": self.collection_name,
                "total_documents": count,
                "embedding_dimension": self.embedding_service.get_embedding_dimension(),
                "categories": categories,
                "sources": sources
            }
            
            return stats
            
        except Exception as e:
            logger.error(f"Error getting stats: {str(e)}")
            raise
    
    def health_check(self) -> Dict[str, Any]:
        """
        Perform health check on vector store
        
        Returns:
            Health status dictionary
        """
        try:
            count = self.collection.count()
            
            health = {
                "status": "healthy" if count > 0 else "empty",
                "collection_name": self.collection_name,
                "document_count": count,
                "persist_directory": self.persist_directory
            }
            
            # Try a test search
            if count > 0:
                try:
                    test_results = self.search("test", top_k=1)
                    health["search_functional"] = True
                except:
                    health["search_functional"] = False
                    health["status"] = "degraded"
            
            return health
            
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e)
            }
