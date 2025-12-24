# 🧪 Real-Time Testing Guide - Avatar AI Backend

**Status:** Ready for Testing  
**Date:** December 24, 2025

---

## 🚀 Quick Start Testing

### 1. Backend Server is Running

The FastAPI backend should be running on `http://localhost:8000`

**Check Status:**
```powershell
curl http://localhost:8000/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-12-24T...",
  "version": "1.0.0",
  "services": {
    "llm": "available",
    "vector_store": "available",
    "memory": "available"
  }
}
```

---

## 📡 API Testing

### 1. Health Check (Simplest Test)

```powershell
# PowerShell
curl http://localhost:8000/health -Headers @{"Content-Type"="application/json"}

# Or with Invoke-WebRequest (more PowerShell-ish)
Invoke-WebRequest -Uri http://localhost:8000/health -Method Get
```

### 2. Ask a Question (Main Feature)

```powershell
$body = @{
    session_id = "test_session_$(Get-Random)"
    question = "How do I submit a timesheet?"
    include_audio = $false
} | ConvertTo-Json

Invoke-WebRequest -Uri http://localhost:8000/ask `
    -Method Post `
    -Headers @{"Content-Type"="application/json"} `
    -Body $body
```

**Expected Response:**
```json
{
  "answer": "To submit a timesheet, log into the system and...",
  "confidence": 0.85,
  "source": "Timesheet User Guide - Section 2.1",
  "agent_path": "supervisor -> knowledge_agent -> synthesizer",
  "processing_time": 2.34,
  "session_id": "test_session_..."
}
```

### 3. Create Session

```powershell
$body = @{
    user_id = "test_user_123"
    preferences = @{ language = "en" }
} | ConvertTo-Json

Invoke-WebRequest -Uri http://localhost:8000/session `
    -Method Post `
    -Headers @{"Content-Type"="application/json"} `
    -Body $body
```

### 4. Multi-Turn Chat

```powershell
$body = @{
    session_id = "your_session_id"
    message = "Can I edit it after submission?"
    history = @()
} | ConvertTo-Json

Invoke-WebRequest -Uri http://localhost:8000/chat `
    -Method Post `
    -Headers @{"Content-Type"="application/json"} `
    -Body $body
```

### 5. Voice Input (if audio file available)

```powershell
$filePath = "C:\path\to\audio.wav"

$form = @{
    audio_file = Get-Item -Path $filePath
}

Invoke-WebRequest -Uri http://localhost:8000/voice `
    -Method Post `
    -Form $form
```

---

## 🔄 Comprehensive Test Scenarios

### Scenario 1: Known Question

**Question:** "How do I submit a timesheet?"  
**Expected:** Direct answer with source  
**Confidence:** > 0.5

```powershell
# Test script
$questions = @(
    "How do I submit a timesheet?",
    "What are the overtime rules?",
    "Can I edit a submitted timesheet?",
    "What is the approval workflow?"
)

foreach ($q in $questions) {
    $body = @{
        session_id = "test_$(Get-Random)"
        question = $q
        include_audio = $false
    } | ConvertTo-Json
    
    $response = Invoke-WebRequest -Uri http://localhost:8000/ask `
        -Method Post `
        -Headers @{"Content-Type"="application/json"} `
        -Body $body
    
    $data = $response.Content | ConvertFrom-Json
    Write-Host "Q: $q"
    Write-Host "A: $($data.answer.Substring(0, 100))..."
    Write-Host "Confidence: $($data.confidence)"
    Write-Host "---`n"
}
```

### Scenario 2: Unknown Question

**Question:** "What's the weather today?"  
**Expected:** "Not found" or similar message  
**Confidence:** < 0.3

```powershell
$questions = @(
    "What's the weather today?",
    "Tell me a joke",
    "How do I cook pasta?"
)

foreach ($q in $questions) {
    $body = @{
        session_id = "test_$(Get-Random)"
        question = $q
        include_audio = $false
    } | ConvertTo-Json
    
    $response = Invoke-WebRequest -Uri http://localhost:8000/ask `
        -Method Post `
        -Headers @{"Content-Type"="application/json"} `
        -Body $body
    
    $data = $response.Content | ConvertFrom-Json
    Write-Host "Q: $q"
    Write-Host "Confidence: $($data.confidence) (should be low)"
    Write-Host "---`n"
}
```

### Scenario 3: Edge Cases

```powershell
# Test edge cases
$edgeCases = @(
    "",                          # Empty question
    "a",                         # Single character
    "?" * 100,                   # Repeated characters
    "@#`$%^&*()",               # Special characters
    "How" + (" do" * 50)        # Very long question
)

foreach ($q in $edgeCases) {
    try {
        $body = @{
            session_id = "edge_case_$(Get-Random)"
            question = $q
            include_audio = $false
        } | ConvertTo-Json
        
        $response = Invoke-WebRequest -Uri http://localhost:8000/ask `
            -Method Post `
            -Headers @{"Content-Type"="application/json"} `
            -Body $body
        
        $data = $response.Content | ConvertFrom-Json
        Write-Host "✓ Handled: $(if ($q.Length -gt 30) { $q.Substring(0, 30) + '...' } else { $q })"
    } catch {
        Write-Host "✗ Error: $($_.Exception.Message)"
    }
}
```

---

## 📊 Performance Testing

### Load Testing (Sequential Requests)

```powershell
# Test 10 sequential requests
$iterations = 10
$times = @()

Write-Host "Running $iterations sequential requests..."

for ($i = 1; $i -le $iterations; $i++) {
    $body = @{
        session_id = "perf_test_$i"
        question = "How do I submit a timesheet?"
        include_audio = $false
    } | ConvertTo-Json
    
    $start = Get-Date
    $response = Invoke-WebRequest -Uri http://localhost:8000/ask `
        -Method Post `
        -Headers @{"Content-Type"="application/json"} `
        -Body $body
    $end = Get-Date
    
    $elapsed = ($end - $start).TotalSeconds
    $times += $elapsed
    
    $data = $response.Content | ConvertFrom-Json
    $apiTime = $data.processing_time
    
    Write-Host "Request $i`: Total: ${elapsed}s, API: ${apiTime}s"
}

$avgTime = ($times | Measure-Object -Average).Average
$maxTime = ($times | Measure-Object -Maximum).Maximum
$minTime = ($times | Measure-Object -Minimum).Minimum

Write-Host "`nPerformance Summary:"
Write-Host "  Average: ${avgTime}s"
Write-Host "  Min: ${minTime}s"
Write-Host "  Max: ${maxTime}s"
Write-Host "  Target: < 3s per request"
```

### Concurrent Users Simulation

```powershell
# Test concurrent requests using jobs
$sessions = 5
$questionsPerSession = 3

Write-Host "Testing with $sessions concurrent sessions..."

$jobs = @()

for ($s = 1; $s -le $sessions; $s++) {
    $job = Start-Job -ScriptBlock {
        param($sessionNum)
        
        for ($q = 1; $q -le 3; $q++) {
            $body = @{
                session_id = "concurrent_${sessionNum}_${q}"
                question = "How do I submit a timesheet?"
                include_audio = $false
            } | ConvertTo-Json
            
            try {
                $response = Invoke-WebRequest -Uri http://localhost:8000/ask `
                    -Method Post `
                    -Headers @{"Content-Type"="application/json"} `
                    -Body $body
                
                Write-Host "Session $sessionNum - Query $q: Success"
            } catch {
                Write-Host "Session $sessionNum - Query $q: Failed"
            }
            
            Start-Sleep -Milliseconds 100
        }
    } -ArgumentList $s
    
    $jobs += $job
}

# Wait for all jobs
$jobs | Wait-Job

# Get results
$jobs | Receive-Job
$jobs | Remove-Job

Write-Host "`nConcurrent test complete"
```

---

## 🔍 Monitoring in Real-Time

### Monitor API Activity

Open another PowerShell window and watch the API logs:

```powershell
# Show logs in real-time (if logging to file)
Get-Content logs/app.log -Tail 0 -Wait
```

### Check API Endpoint Response Times

```powershell
# Monitor response times
function Test-ResponseTime {
    param(
        [string]$Question = "How do I submit a timesheet?",
        [int]$Iterations = 5
    )
    
    $times = @()
    
    for ($i = 1; $i -le $Iterations; $i++) {
        $body = @{
            session_id = "time_test_$i"
            question = $Question
            include_audio = $false
        } | ConvertTo-Json
        
        $start = [System.Diagnostics.Stopwatch]::StartNew()
        $response = Invoke-WebRequest -Uri http://localhost:8000/ask `
            -Method Post `
            -Headers @{"Content-Type"="application/json"} `
            -Body $body
        $start.Stop()
        
        $times += $start.Elapsed.TotalSeconds
        Write-Host "[$i] Response time: $([Math]::Round($start.Elapsed.TotalSeconds, 2))s"
    }
    
    Write-Host "`nAverage: $([Math]::Round(($times | Measure-Object -Average).Average, 2))s"
}

Test-ResponseTime
```

---

## 📊 Test Results Template

Create a file `TEST_RESULTS.md` to document your testing:

```markdown
# Test Results - December 24, 2025

## Health Check
- [x] Service responding
- [x] All components healthy
- Timestamp: 2025-12-24 10:30:00

## API Tests
### Known Questions
- [x] "How do I submit a timesheet?" - ✓ PASS
- [x] "What are overtime rules?" - ✓ PASS
- [x] "Can I edit approved timesheet?" - ✓ PASS

### Unknown Questions
- [x] "What's the weather?" - ✓ Handled gracefully
- [x] "Tell me a joke" - ✓ Handled gracefully

### Performance
- Average Response Time: 2.34s
- Max Response Time: 3.12s
- Min Response Time: 1.89s
- Target: < 3s per request ✓ PASS

### Concurrent Users
- Tested with 5 sessions × 3 queries = 15 total
- Success Rate: 100%
- No errors or timeouts

## Issues Found
- None

## Notes
- System performing well
- Ready for production deployment
```

---

## 🐛 Debugging Tips

### Enable Verbose Logging

```powershell
# Set log level to DEBUG
$env:LOG_LEVEL = "DEBUG"

# Restart server
# Then run tests again
```

### Capture Full Response

```powershell
$response = Invoke-WebRequest -Uri http://localhost:8000/ask `
    -Method Post `
    -Headers @{"Content-Type"="application/json"} `
    -Body $body

# View raw response
$response.Content | ConvertFrom-Json | ConvertTo-Json -Depth 10

# View response headers
$response.Headers
```

### Check Vector DB

```powershell
# Query ChromaDB directly (if exposed on 8001)
curl http://localhost:8001/api/v1/collections

# Get collection info
Invoke-WebRequest -Uri http://localhost:8001/api/v1/collections -Method Get
```

---

## ✅ Testing Checklist

- [ ] Health check endpoint responds
- [ ] Known questions answered with high confidence
- [ ] Unknown questions handled gracefully
- [ ] Edge cases don't crash the system
- [ ] Response time < 3 seconds
- [ ] Source attribution provided
- [ ] Session management works
- [ ] Multi-turn conversations work
- [ ] Confidence scores reasonable (0-1 range)
- [ ] No API errors in logs
- [ ] No memory leaks over time

---

## 🎯 Next Steps After Testing

1. ✅ Verify all tests pass
2. 📊 Document test results
3. 🔧 Address any issues found
4. 📦 Prepare for Docker deployment
5. 🚀 Deploy to production

---

**Ready to test? Start the server with:**
```powershell
python start_server.py
```

**Then run test scenarios in another terminal!**
