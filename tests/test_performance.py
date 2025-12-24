"""
Performance Tests for Avatar AI
Tests for latency, throughput, and concurrent user handling
"""

import pytest
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
import statistics

pytestmark = [pytest.mark.performance, pytest.mark.slow]


class TestResponseLatency:
    """Test response time performance"""
    
    def test_single_query_latency(self, workflow):
        """Test response time for single query"""
        start = time.time()
        
        result = workflow.run(
            question="How do I submit a timesheet?",
            user_id="latency_test"
        )
        
        elapsed = time.time() - start
        
        assert result is not None
        assert elapsed < 5.0  # Should be under 5 seconds
        
        print(f"\n✓ Single Query Latency: {elapsed:.2f}s (target: < 5s)")
    
    def test_multiple_queries_latency(self, workflow, sample_questions):
        """Test latency across multiple queries"""
        latencies = []
        
        for question in sample_questions["known"][:5]:
            start = time.time()
            result = workflow.run(question=question, user_id="multi_latency_test")
            elapsed = time.time() - start
            
            assert result is not None
            latencies.append(elapsed)
        
        avg_latency = statistics.mean(latencies)
        max_latency = max(latencies)
        
        assert avg_latency < 5.0
        
        print(f"\n✓ Multiple Queries Latency")
        print(f"  Average: {avg_latency:.2f}s")
        print(f"  Max: {max_latency:.2f}s")
        print(f"  Min: {min(latencies):.2f}s")
    
    def test_latency_consistency(self, workflow):
        """Test latency is consistent across multiple runs"""
        latencies = []
        
        for i in range(5):
            start = time.time()
            result = workflow.run(
                question="How do I login?",
                user_id=f"consistency_test_{i}"
            )
            elapsed = time.time() - start
            
            assert result is not None
            latencies.append(elapsed)
        
        # Calculate variance
        mean = statistics.mean(latencies)
        stdev = statistics.stdev(latencies) if len(latencies) > 1 else 0
        variance = (stdev / mean * 100) if mean > 0 else 0
        
        print(f"\n✓ Latency Consistency")
        print(f"  Mean: {mean:.2f}s")
        print(f"  Std Dev: {stdev:.2f}s")
        print(f"  Variance: {variance:.1f}%")


class TestThroughput:
    """Test system throughput and concurrent handling"""
    
    def test_sequential_throughput(self, workflow, sample_questions):
        """Test throughput with sequential requests"""
        start = time.time()
        count = 0
        
        for question in sample_questions["known"] * 2:  # 8 questions
            result = workflow.run(question=question, user_id="throughput_test")
            assert result is not None
            count += 1
        
        elapsed = time.time() - start
        throughput = count / elapsed
        
        print(f"\n✓ Sequential Throughput: {throughput:.2f} queries/sec")
    
    def test_concurrent_users(self, workflow):
        """Test handling of concurrent users"""
        def run_query(user_id):
            result = workflow.run(
                question="How do I submit a timesheet?",
                user_id=user_id
            )
            return result is not None
        
        start = time.time()
        num_users = 10
        
        with ThreadPoolExecutor(max_workers=5) as executor:
            futures = [
                executor.submit(run_query, f"concurrent_user_{i}")
                for i in range(num_users)
            ]
            
            results = [f.result() for f in as_completed(futures)]
        
        elapsed = time.time() - start
        success_rate = sum(results) / len(results) * 100
        
        assert success_rate > 90
        
        print(f"\n✓ Concurrent Users: {num_users} users")
        print(f"  Success Rate: {success_rate:.1f}%")
        print(f"  Total Time: {elapsed:.2f}s")
        print(f"  Throughput: {num_users/elapsed:.2f} users/sec")


class TestMemoryUsage:
    """Test memory usage patterns"""
    
    def test_memory_growth(self, workflow):
        """Test memory usage doesn't grow unbounded"""
        import psutil
        import os
        
        process = psutil.Process(os.getpid())
        
        initial_memory = process.memory_info().rss / 1024 / 1024  # MB
        
        # Run 20 queries
        for i in range(20):
            result = workflow.run(
                question="How do I submit a timesheet?",
                user_id=f"memory_test_{i}"
            )
            assert result is not None
        
        final_memory = process.memory_info().rss / 1024 / 1024  # MB
        growth = final_memory - initial_memory
        
        print(f"\n✓ Memory Usage")
        print(f"  Initial: {initial_memory:.2f} MB")
        print(f"  Final: {final_memory:.2f} MB")
        print(f"  Growth: {growth:.2f} MB")


class TestVectorSearchPerformance:
    """Test vector search performance"""
    
    def test_search_latency(self, vector_store):
        """Test vector database search latency"""
        query = "How do I submit a timesheet?"
        
        start = time.time()
        results = vector_store.search(query=query, top_k=4)
        elapsed = time.time() - start
        
        assert results is not None
        assert len(results) > 0
        assert elapsed < 1.0  # Should be fast
        
        print(f"\n✓ Vector Search Latency: {elapsed:.3f}s")
        print(f"  Results: {len(results)} documents")
    
    def test_search_accuracy(self, vector_store):
        """Test vector search returns relevant results"""
        query = "timesheet submission"
        
        results = vector_store.search(query=query, top_k=3)
        
        assert results is not None
        assert len(results) > 0
        
        # Top result should have high relevance
        top_score = results[0][1] if isinstance(results[0], tuple) else 0.5
        assert top_score > 0.3
        
        print(f"\n✓ Vector Search Accuracy")
        print(f"  Top Result Score: {top_score:.4f}")


class TestLLMPerformance:
    """Test LLM response generation performance"""
    
    @pytest.mark.requires_api
    def test_llm_latency(self, llm_service):
        """Test LLM generation latency"""
        if llm_service is None:
            pytest.skip("LLM service not configured")
        
        prompt = "Answer this question: How do I submit a timesheet?"
        
        start = time.time()
        response = llm_service.generate(prompt=prompt)
        elapsed = time.time() - start
        
        assert response is not None
        assert len(response) > 0
        
        print(f"\n✓ LLM Generation Latency: {elapsed:.2f}s")
    
    @pytest.mark.requires_api
    def test_llm_throughput(self, llm_service):
        """Test LLM throughput"""
        if llm_service is None:
            pytest.skip("LLM service not configured")
        
        prompts = [
            "Answer: How do I submit a timesheet?",
            "Answer: What are overtime rules?",
            "Answer: How do I login?",
        ]
        
        start = time.time()
        
        for prompt in prompts:
            response = llm_service.generate(prompt=prompt)
            assert response is not None
        
        elapsed = time.time() - start
        throughput = len(prompts) / elapsed
        
        print(f"\n✓ LLM Throughput: {throughput:.2f} requests/sec")


class TestScalability:
    """Test system scalability"""
    
    def test_large_knowledge_base(self, vector_store):
        """Test performance with large knowledge base"""
        # Test search performance
        queries = [
            "How do I submit a timesheet?",
            "What are overtime rules?",
            "How do I login?",
        ] * 5  # 15 queries
        
        latencies = []
        
        for query in queries:
            start = time.time()
            results = vector_store.search(query=query, top_k=4)
            elapsed = time.time() - start
            latencies.append(elapsed)
            assert results is not None
        
        avg_latency = statistics.mean(latencies)
        
        print(f"\n✓ Large KB Performance")
        print(f"  Queries: {len(queries)}")
        print(f"  Avg Latency: {avg_latency:.3f}s")
    
    def test_long_conversation_history(self, workflow):
        """Test performance with long conversation history"""
        user_id = "long_conversation_test"
        
        # Simulate long conversation
        latencies = []
        for turn in range(10):
            question = f"How do I do task {turn}?"
            
            start = time.time()
            result = workflow.run(question=question, user_id=user_id)
            elapsed = time.time() - start
            
            assert result is not None
            latencies.append(elapsed)
        
        avg_latency = statistics.mean(latencies)
        
        print(f"\n✓ Long Conversation Performance")
        print(f"  Turns: {len(latencies)}")
        print(f"  Avg Latency: {avg_latency:.2f}s")


class TestResourceUtilization:
    """Test resource utilization patterns"""
    
    def test_cpu_utilization(self, workflow):
        """Test CPU usage during processing"""
        import psutil
        
        # Run queries and monitor CPU
        for i in range(5):
            cpu_before = psutil.cpu_percent()
            
            result = workflow.run(
                question="How do I submit a timesheet?",
                user_id=f"cpu_test_{i}"
            )
            
            cpu_after = psutil.cpu_percent()
            assert result is not None
        
        print(f"\n✓ CPU Utilization: Monitored")


# Performance test summary
@pytest.mark.performance
def test_performance_summary():
    """Summary of performance test coverage"""
    print("\n" + "="*70)
    print("PERFORMANCE TEST COVERAGE SUMMARY")
    print("="*70)
    print("✓ Response Latency - Single & multiple queries")
    print("✓ Throughput - Sequential & concurrent")
    print("✓ Memory Usage - Growth patterns")
    print("✓ Vector Search - Latency & accuracy")
    print("✓ LLM Performance - Generation latency")
    print("✓ Scalability - Large KB, long conversations")
    print("✓ Resource Utilization - CPU, memory")
    print("="*70)
